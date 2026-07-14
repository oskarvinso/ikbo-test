import { useState } from 'react'
import { useNavigate, Link as RouterLink } from 'react-router-dom'
import {
  Box, Card, CardContent, TextField, Button, Typography, Alert,
  FormControl, InputLabel, Select, MenuItem, Link,
} from '@mui/material'
import { useAuth } from '../context/AuthContext'

export default function RegisterPage() {
  const { register } = useAuth()
  const navigate = useNavigate()
  const [form, setForm] = useState({ name: '', email: '', password: '', role: 'CLIENT' })
  const [error, setError] = useState('')
  const [loading, setLoading] = useState(false)

  const handleChange = (e) => setForm({ ...form, [e.target.name]: e.target.value })

  const handleSubmit = async (e) => {
    e.preventDefault()
    setError('')
    setLoading(true)
    try {
      await register(form)
      navigate('/')
    } catch (err) {
      setError(err.response?.data?.error || 'Error al registrar')
    } finally {
      setLoading(false)
    }
  }

  return (
    <Box display="flex" justifyContent="center" alignItems="center" minHeight="100vh" bgcolor="#f5f5f5">
      <Card sx={{ width: 400, p: 2 }}>
        <CardContent>
          <Typography variant="h5" textAlign="center" mb={3} fontWeight="bold">
            Crear Cuenta
          </Typography>
          {error && <Alert severity="error" sx={{ mb: 2 }}>{error}</Alert>}
          <form onSubmit={handleSubmit}>
            <TextField fullWidth label="Nombre" name="name" value={form.name}
              onChange={handleChange} margin="normal" required />
            <TextField fullWidth label="Email" name="email" type="email" value={form.email}
              onChange={handleChange} margin="normal" required />
            <TextField fullWidth label="Contraseña" name="password" type="password" value={form.password}
              onChange={handleChange} margin="normal" required />
            <FormControl fullWidth margin="normal">
              <InputLabel>Rol</InputLabel>
              <Select name="role" value={form.role} label="Rol" onChange={handleChange}>
                <MenuItem value="CLIENT">Cliente</MenuItem>
                <MenuItem value="SUPPLIER">Proveedor</MenuItem>
              </Select>
            </FormControl>
            <Button fullWidth variant="contained" type="submit" sx={{ mt: 3 }} disabled={loading}>
              {loading ? 'Registrando...' : 'Registrarse'}
            </Button>
          </form>
          <Typography textAlign="center" mt={2}>
            ¿Ya tienes cuenta?{' '}
            <Link component={RouterLink} to="/login">Inicia sesión</Link>
          </Typography>
        </CardContent>
      </Card>
    </Box>
  )
}
