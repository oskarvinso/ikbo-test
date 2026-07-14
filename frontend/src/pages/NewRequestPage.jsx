import { useState } from 'react'
import { useNavigate } from 'react-router-dom'
import {
  Box, Card, CardContent, TextField, Button, Typography, Alert,
} from '@mui/material'
import { requestService } from '../services/api'

export default function NewRequestPage() {
  const navigate = useNavigate()
  const [form, setForm] = useState({ title: '', description: '', quantity: '' })
  const [error, setError] = useState('')
  const [loading, setLoading] = useState(false)

  const handleChange = (e) => setForm({ ...form, [e.target.name]: e.target.value })

  const handleSubmit = async (e) => {
    e.preventDefault()
    setError('')
    setLoading(true)
    try {
      await requestService.create({
        ...form,
        quantity: parseInt(form.quantity, 10),
      })
      navigate('/requests')
    } catch (err) {
      setError(err.response?.data?.error || 'Error al crear solicitud')
    } finally {
      setLoading(false)
    }
  }

  return (
    <Box maxWidth={600}>
      <Typography variant="h4" mb={3}>Nueva Solicitud</Typography>
      {error && <Alert severity="error" sx={{ mb: 2 }}>{error}</Alert>}
      <Card>
        <CardContent>
          <form onSubmit={handleSubmit}>
            <TextField fullWidth label="Título" name="title" value={form.title}
              onChange={handleChange} margin="normal" required />
            <TextField fullWidth label="Descripción" name="description" value={form.description}
              onChange={handleChange} margin="normal" multiline rows={3} />
            <TextField fullWidth label="Cantidad" name="quantity" type="number" value={form.quantity}
              onChange={handleChange} margin="normal" required />
            <Box display="flex" gap={2} mt={3}>
              <Button variant="outlined" onClick={() => navigate('/requests')}>Cancelar</Button>
              <Button variant="contained" type="submit" disabled={loading}>
                {loading ? 'Creando...' : 'Crear Solicitud'}
              </Button>
            </Box>
          </form>
        </CardContent>
      </Card>
    </Box>
  )
}
