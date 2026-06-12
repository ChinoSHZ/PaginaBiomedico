import { useState } from 'react'
import api from '../../services/api'

const emptyForm = {
  num_licitacion:           '',
  num_procedimiento:        '',
  num_contrato:             '',
  hospital_nombre:          '',
  hospital_clues:           '',
  hospital_entidad:         '',
  hospital_localidad:       '',
  hospital_direccion:       '',
  hospital_telefono:        '',
  hospital_correo:          '',
  proveedor_nombre:         '',
  proveedor_correo:         '',
  proveedor_telefono:       '',
  proveedor_telefono_corto: '',
  proveedor_direccion:      '',
  proveedor_rfc:            '',
  proveedor_web:            '',
  proveedor_almacen:        '',
  equipo_descripcion:       '',
  equipo_cantidad:          '1',
  equipo_marca:             '',
  equipo_modelo:            '',
  equipo_serie:             '',
  periodicidad:             'Semestral',
  total_mantenimientos:     '2',
  subpartida:               '',
  representante_nombre:     '',
  fecha_recepcion:          '',
  fecha_validacion:         '',
}

const emptyMant = { fecha_limite: '', fecha_propuesta: '' }

export default function FormatoA() {
  const [form, setForm]           = useState(emptyForm)
  const [mantenimientos, setMant] = useState([{ ...emptyMant }, { ...emptyMant }])
  const [generating, setGenerating] = useState(false)
  const [errors, setErrors]       = useState({})
  const [success, setSuccess]     = useState('')

  const set = (key, val) => setForm(prev => ({ ...prev, [key]: val }))

  const setMantField = (idx, key, val) => {
    setMant(prev => prev.map((m, i) => i === idx ? { ...m, [key]: val } : m))
  }

  const addMant = () => {
    setMant(prev => [...prev, { ...emptyMant }])
    set('total_mantenimientos', String(mantenimientos.length + 1))
  }

  const removeMant = (idx) => {
    if (mantenimientos.length === 1) return
    setMant(prev => prev.filter((_, i) => i !== idx))
    set('total_mantenimientos', String(mantenimientos.length - 1))
  }

  const handleGenerate = async () => {
    setErrors({})
    setSuccess('')
    setGenerating(true)
    try {
      const payload = { ...form, total_mantenimientos: String(mantenimientos.length), mantenimientos }
      const res = await api.post('/pdf/formato-a', payload, { responseType: 'blob' })
      const url = window.URL.createObjectURL(new Blob([res.data], { type: 'application/pdf' }))
      const a   = document.createElement('a')
      a.href    = url
      a.download = `Formato_A_${form.hospital_nombre || 'calendario'}.pdf`
      a.click()
      window.URL.revokeObjectURL(url)
      setSuccess('PDF generado y descargado correctamente.')
      setTimeout(() => setSuccess(''), 4000)
    } catch (err) {
      if (err.response?.status === 422) {
        setErrors(err.response.data.errors || {})
      } else {
        setErrors({ general: ['Error al generar el PDF. Verifica que el servidor esté activo.'] })
      }
    } finally {
      setGenerating(false)
    }
  }

  const handleReset = () => {
    setForm(emptyForm)
    setMant([{ ...emptyMant }, { ...emptyMant }])
    setErrors({})
    setSuccess('')
  }

  return (
    <div style={s.container}>

      {/* Header */}
      <div style={s.header}>
        <div>
          <h1 style={s.title}>Formato A — Calendario de Mantenimientos</h1>
          <p style={s.subtitle}>Completa los campos para generar el PDF oficial</p>
        </div>
        <div style={{ display: 'flex', gap: '10px' }}>
          <button style={s.btnSecondary} onClick={handleReset}>Limpiar</button>
          <button style={{ ...s.btnPrimary, opacity: generating ? 0.7 : 1 }}
            onClick={handleGenerate} disabled={generating}>
            {generating ? '⏳ Generando...' : '⬇ Generar PDF'}
          </button>
        </div>
      </div>

      {success && <div style={s.successBox}>✅ {success}</div>}
      {errors.general && <div style={s.errorBox}>{errors.general[0]}</div>}

      {/* Sección: Licitación */}
      <div style={s.section}>
        <div style={s.sectionHeader}>📋 Datos de la Licitación</div>
        <div style={s.grid3}>
          <Field label="Núm. Licitación"   error={errors.num_licitacion}>
            <input style={s.input} value={form.num_licitacion}
              onChange={e => set('num_licitacion', e.target.value)}
              placeholder="LA-47-AYO-047AYO 954-N-242-2025" />
          </Field>
          <Field label="Núm. Procedimiento" error={errors.num_procedimiento}>
            <input style={s.input} value={form.num_procedimiento}
              onChange={e => set('num_procedimiento', e.target.value)}
              placeholder="LA-47-AYO-047AYO954-N-242-2025" />
          </Field>
          <Field label="Núm. Contrato" error={errors.num_contrato}>
            <input style={s.input} value={form.num_contrato}
              onChange={e => set('num_contrato', e.target.value)}
              placeholder="IB/2471/2025" />
          </Field>
        </div>
      </div>

      {/* Sección: Establecimiento */}
      <div style={s.section}>
        <div style={s.sectionHeader}>🏥 Datos del Establecimiento de Salud</div>
        <div style={s.grid2}>
          <Field label="Nombre del hospital" error={errors.hospital_nombre}>
            <input style={s.input} value={form.hospital_nombre}
              onChange={e => set('hospital_nombre', e.target.value)}
              placeholder="Hospital General Ajusco Medio" />
          </Field>
          <Field label="CLUES" error={errors.hospital_clues}>
            <input style={s.input} value={form.hospital_clues}
              onChange={e => set('hospital_clues', e.target.value)}
              placeholder="DFIMB002674" />
          </Field>
          <Field label="Entidad federativa" error={errors.hospital_entidad}>
            <input style={s.input} value={form.hospital_entidad}
              onChange={e => set('hospital_entidad', e.target.value)}
              placeholder="Ciudad de México" />
          </Field>
          <Field label="Localidad" error={errors.hospital_localidad}>
            <input style={s.input} value={form.hospital_localidad}
              onChange={e => set('hospital_localidad', e.target.value)}
              placeholder="Tlalpan" />
          </Field>
          <Field label="Teléfono" error={errors.hospital_telefono}>
            <input style={s.input} value={form.hospital_telefono}
              onChange={e => set('hospital_telefono', e.target.value)}
              placeholder="555 4467966" />
          </Field>
          <Field label="Correo electrónico" error={errors.hospital_correo}>
            <input style={s.input} value={form.hospital_correo}
              onChange={e => set('hospital_correo', e.target.value)}
              placeholder="direccion@hospital.com" />
          </Field>
        </div>
        <Field label="Dirección completa" error={errors.hospital_direccion}>
          <input style={s.input} value={form.hospital_direccion}
            onChange={e => set('hospital_direccion', e.target.value)}
            placeholder="Calle, No., Colonia, C.P., Municipio, Estado." />
        </Field>
      </div>

      {/* Sección: Proveedor */}
      <div style={s.section}>
        <div style={s.sectionHeader}>🏢 Datos del Proveedor</div>
        <div style={s.grid2}>
          <Field label="Nombre del proveedor" error={errors.proveedor_nombre}>
            <input style={s.input} value={form.proveedor_nombre}
              onChange={e => set('proveedor_nombre', e.target.value)}
              placeholder="InVitro Diagnostics México S.A. de C.V." />
          </Field>
          <Field label="Correo electrónico" error={errors.proveedor_correo}>
            <input style={s.input} value={form.proveedor_correo}
              onChange={e => set('proveedor_correo', e.target.value)}
              placeholder="contacto@proveedor.mx" />
          </Field>
          <Field label="Teléfono completo" error={errors.proveedor_telefono}>
            <input style={s.input} value={form.proveedor_telefono}
              onChange={e => set('proveedor_telefono', e.target.value)}
              placeholder="+52 (55) 3487 9146 y +52 (55) 4800 2020" />
          </Field>
          <Field label="Teléfono corto (pie de página)" error={errors.proveedor_telefono_corto}>
            <input style={s.input} value={form.proveedor_telefono_corto}
              onChange={e => set('proveedor_telefono_corto', e.target.value)}
              placeholder="55 3487 9146" />
          </Field>
          <Field label="RFC" error={errors.proveedor_rfc}>
            <input style={s.input} value={form.proveedor_rfc}
              onChange={e => set('proveedor_rfc', e.target.value)}
              placeholder="IDM2101298F7" />
          </Field>
          <Field label="Sitio web" error={errors.proveedor_web}>
            <input style={s.input} value={form.proveedor_web}
              onChange={e => set('proveedor_web', e.target.value)}
              placeholder="www.proveedor.mx" />
          </Field>
        </div>
        <div style={s.grid2}>
          <Field label="Dirección corporativo" error={errors.proveedor_direccion}>
            <input style={s.input} value={form.proveedor_direccion}
              onChange={e => set('proveedor_direccion', e.target.value)}
              placeholder="Av. Cuauhtémoc No. 806 Int. A1204, CDMX." />
          </Field>
          <Field label="Dirección almacén" error={errors.proveedor_almacen}>
            <input style={s.input} value={form.proveedor_almacen}
              onChange={e => set('proveedor_almacen', e.target.value)}
              placeholder="Juan Ruiz de Alarcón no. 11, Cuernavaca." />
          </Field>
        </div>
      </div>

      {/* Sección: Equipo */}
      <div style={s.section}>
        <div style={s.sectionHeader}>🔬 Datos de Identificación del Equipo</div>
        <div style={s.grid2}>
          <Field label="Descripción del equipo" error={errors.equipo_descripcion}>
            <input style={s.input} value={form.equipo_descripcion}
              onChange={e => set('equipo_descripcion', e.target.value)}
              placeholder="Microscopio Para Neurocirugía" />
          </Field>
          <Field label="Cantidad" error={errors.equipo_cantidad}>
            <input style={s.input} type="number" min="1" value={form.equipo_cantidad}
              onChange={e => set('equipo_cantidad', e.target.value)} />
          </Field>
          <Field label="Marca" error={errors.equipo_marca}>
            <input style={s.input} value={form.equipo_marca}
              onChange={e => set('equipo_marca', e.target.value)}
              placeholder="MOLLER WEDEL" />
          </Field>
          <Field label="Modelo" error={errors.equipo_modelo}>
            <input style={s.input} value={form.equipo_modelo}
              onChange={e => set('equipo_modelo', e.target.value)}
              placeholder="HI-R 700" />
          </Field>
          <Field label="Serie(s)" error={errors.equipo_serie}>
            <input style={s.input} value={form.equipo_serie}
              onChange={e => set('equipo_serie', e.target.value)}
              placeholder="361" />
          </Field>
        </div>
      </div>

      {/* Sección: Mantenimiento */}
      <div style={s.section}>
        <div style={s.sectionHeader}>🔧 Datos de Mantenimiento</div>
        <div style={s.grid3}>
          <Field label="Periodicidad" error={errors.periodicidad}>
            <select style={s.input} value={form.periodicidad}
              onChange={e => set('periodicidad', e.target.value)}>
              <option>Semestral</option>
              <option>Trimestral</option>
              <option>Anual</option>
              <option>Mensual</option>
              <option>Bimestral</option>
            </select>
          </Field>
          <Field label="Subpartida" error={errors.subpartida}>
            <input style={s.input} value={form.subpartida}
              onChange={e => set('subpartida', e.target.value)}
              placeholder="53.04" />
          </Field>
          <Field label="Representante del licitante" error={errors.representante_nombre}>
            <input style={s.input} value={form.representante_nombre}
              onChange={e => set('representante_nombre', e.target.value)}
              placeholder="NOMBRE APELLIDO APELLIDO" />
          </Field>
        </div>

        {/* Fechas de mantenimiento */}
        <div style={s.mantHeader}>
          <span style={s.mantTitle}>Fechas de mantenimiento ({mantenimientos.length})</span>
          <button style={s.btnAdd} onClick={addMant}>+ Agregar mantenimiento</button>
        </div>

        {mantenimientos.map((m, idx) => (
          <div key={idx} style={s.mantRow}>
            <div style={s.mantNum}>#{idx + 1}</div>
            <Field label="Fecha límite" style={{ flex: 1 }}>
              <input style={s.input} value={m.fecha_limite}
                onChange={e => setMantField(idx, 'fecha_limite', e.target.value)}
                placeholder="20 de agosto de 2025" />
            </Field>
            <Field label="Fecha propuesta" style={{ flex: 1 }}>
              <input style={s.input} value={m.fecha_propuesta}
                onChange={e => setMantField(idx, 'fecha_propuesta', e.target.value)}
                placeholder="15 de agosto de 2025 (opcional)" />
            </Field>
            <button style={s.btnRemove} onClick={() => removeMant(idx)}
              disabled={mantenimientos.length === 1}>✕</button>
          </div>
        ))}
      </div>

      {/* Sección: Validación */}
      <div style={s.section}>
        <div style={s.sectionHeader}>✅ Validación del Supervisor</div>
        <div style={s.grid2}>
          <Field label="Fecha de recepción del calendario" error={errors.fecha_recepcion}>
            <input style={s.input} value={form.fecha_recepcion}
              onChange={e => set('fecha_recepcion', e.target.value)}
              placeholder="26 de junio de 2025" />
          </Field>
          <Field label="Fecha de validación del calendario" error={errors.fecha_validacion}>
            <input style={s.input} value={form.fecha_validacion}
              onChange={e => set('fecha_validacion', e.target.value)}
              placeholder="26 de junio de 2025" />
          </Field>
        </div>
      </div>

      {/* Botones finales */}
      <div style={s.footer}>
        <button style={s.btnSecondary} onClick={handleReset}>Limpiar formulario</button>
        <button style={{ ...s.btnPrimary, opacity: generating ? 0.7 : 1 }}
          onClick={handleGenerate} disabled={generating}>
          {generating ? '⏳ Generando PDF...' : '⬇ Generar y Descargar PDF'}
        </button>
      </div>

    </div>
  )
}

function Field({ label, error, children, style: extraStyle }) {
  return (
    <div style={{ display: 'flex', flexDirection: 'column', gap: '4px', ...extraStyle }}>
      <label style={s.label}>{label}</label>
      {children}
      {error && <span style={s.error}>{Array.isArray(error) ? error[0] : error}</span>}
    </div>
  )
}

const s = {
  container:     { padding: '28px', fontFamily: 'system-ui, sans-serif', maxWidth: '1100px', margin: '0 auto' },
  header:        { display: 'flex', justifyContent: 'space-between', alignItems: 'flex-start', marginBottom: '24px' },
  title:         { fontSize: '20px', fontWeight: '700', color: '#0f172a', margin: '0 0 4px 0' },
  subtitle:      { fontSize: '13px', color: '#64748b', margin: 0 },
  successBox:    { background: '#f0fdf4', border: '1px solid #bbf7d0', borderRadius: '8px', padding: '12px 16px', fontSize: '13px', color: '#15803d', marginBottom: '16px' },
  errorBox:      { background: '#fef2f2', border: '1px solid #fecaca', borderRadius: '8px', padding: '12px 16px', fontSize: '13px', color: '#dc2626', marginBottom: '16px' },
  section:       { background: '#fff', border: '1px solid #e2e8f0', borderRadius: '12px', padding: '20px', marginBottom: '16px' },
  sectionHeader: { fontSize: '13px', fontWeight: '700', color: '#0f172a', marginBottom: '16px', paddingBottom: '10px', borderBottom: '1px solid #f1f5f9' },
  grid2:         { display: 'grid', gridTemplateColumns: '1fr 1fr', gap: '14px', marginBottom: '14px' },
  grid3:         { display: 'grid', gridTemplateColumns: '1fr 1fr 1fr', gap: '14px', marginBottom: '14px' },
  label:         { fontSize: '12px', fontWeight: '600', color: '#374151' },
  input:         { padding: '8px 10px', border: '1.5px solid #e2e8f0', borderRadius: '7px', fontSize: '13px', color: '#0f172a', outline: 'none', width: '100%', boxSizing: 'border-box' },
  error:         { fontSize: '11px', color: '#dc2626' },
  mantHeader:    { display: 'flex', justifyContent: 'space-between', alignItems: 'center', marginBottom: '10px', marginTop: '4px' },
  mantTitle:     { fontSize: '12px', fontWeight: '600', color: '#374151' },
  mantRow:       { display: 'flex', alignItems: 'flex-end', gap: '10px', marginBottom: '10px', background: '#f8fafc', padding: '12px', borderRadius: '8px' },
  mantNum:       { fontSize: '13px', fontWeight: '700', color: '#7B3FA0', minWidth: '24px', paddingBottom: '8px' },
  btnAdd:        { padding: '6px 14px', background: '#f1f5f9', color: '#334155', border: '1px solid #e2e8f0', borderRadius: '7px', fontSize: '12px', cursor: 'pointer' },
  btnRemove:     { padding: '6px 10px', background: '#fee2e2', color: '#dc2626', border: 'none', borderRadius: '7px', fontSize: '12px', cursor: 'pointer', marginBottom: '1px' },
  footer:        { display: 'flex', justifyContent: 'flex-end', gap: '12px', marginTop: '8px' },
  btnPrimary:    { padding: '10px 22px', background: '#7B3FA0', color: '#fff', border: 'none', borderRadius: '8px', fontSize: '14px', fontWeight: '600', cursor: 'pointer' },
  btnSecondary:  { padding: '10px 22px', background: '#f1f5f9', color: '#334155', border: 'none', borderRadius: '8px', fontSize: '14px', cursor: 'pointer' },
}