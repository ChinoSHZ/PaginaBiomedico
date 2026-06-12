<?php

namespace App\Http\Controllers;

use Illuminate\Http\Request;
use Illuminate\Support\Str;
use Symfony\Component\HttpFoundation\BinaryFileResponse;

class PdfController extends Controller
{
    public function generarFormatoA(Request $request): BinaryFileResponse
    {
        $data = $request->validate([
            'num_licitacion'          => 'required|string',
            'num_procedimiento'       => 'required|string',
            'num_contrato'            => 'required|string',
            'hospital_nombre'         => 'required|string',
            'hospital_clues'          => 'required|string',
            'hospital_entidad'        => 'required|string',
            'hospital_localidad'      => 'required|string',
            'hospital_direccion'      => 'required|string',
            'hospital_telefono'       => 'required|string',
            'hospital_correo'         => 'required|string',
            'proveedor_nombre'        => 'required|string',
            'proveedor_correo'        => 'required|string',
            'proveedor_telefono'      => 'required|string',
            'proveedor_telefono_corto'=> 'required|string',
            'proveedor_direccion'     => 'required|string',
            'proveedor_rfc'           => 'required|string',
            'proveedor_web'           => 'required|string',
            'proveedor_almacen'       => 'required|string',
            'equipo_descripcion'      => 'required|string',
            'equipo_cantidad'         => 'required|string',
            'equipo_marca'            => 'required|string',
            'equipo_modelo'           => 'required|string',
            'equipo_serie'            => 'required|string',
            'periodicidad'            => 'required|string',
            'total_mantenimientos'    => 'required|string',
            'subpartida'              => 'required|string',
            'mantenimientos'          => 'required|array|min:1',
            'mantenimientos.*.fecha_limite'    => 'required|string',
            'mantenimientos.*.fecha_propuesta' => 'nullable|string',
            'representante_nombre'    => 'required|string',
            'fecha_recepcion'         => 'required|string',
            'fecha_validacion'        => 'required|string',
        ]);

        // Ruta del script Python y del PDF de salida
        $scriptPath = base_path('scripts/generate_formato_a.py');
        $outputPath = storage_path('app/public/pdfs/' . Str::uuid() . '_formato_a.pdf');

        // Crear carpeta si no existe
        if (!file_exists(dirname($outputPath))) {
            mkdir(dirname($outputPath), 0755, true);
        }

        // Ruta al Python del entorno virtual
        $pythonPath = base_path('../.venv/Scripts/python.exe');
        if (!file_exists($pythonPath)) {
            $pythonPath = 'python'; // fallback al Python del sistema
        }

        // Ejecutar el script Python pasando los datos por stdin
        $json        = json_encode($data);
        $escapedJson = str_replace("'", "'\\''", $json);
        $command     = "\"{$pythonPath}\" \"{$scriptPath}\" \"{$outputPath}\"";

        $descriptors = [
            0 => ['pipe', 'r'],
            1 => ['pipe', 'w'],
            2 => ['pipe', 'w'],
        ];

        $process = proc_open($command, $descriptors, $pipes);

        if (!is_resource($process)) {
            abort(500, 'No se pudo ejecutar el generador de PDF.');
        }

        fwrite($pipes[0], $json);
        fclose($pipes[0]);

        $stdout = stream_get_contents($pipes[1]);
        $stderr = stream_get_contents($pipes[2]);
        fclose($pipes[1]);
        fclose($pipes[2]);

        $exitCode = proc_close($process);

        if ($exitCode !== 0 || !file_exists($outputPath)) {
            abort(500, 'Error al generar el PDF: ' . $stderr);
        }

        return response()->download(
            $outputPath,
            'Formato_A_Calendario_Mantenimiento.pdf',
            ['Content-Type' => 'application/pdf']
        )->deleteFileAfterSend(true);
    }
}