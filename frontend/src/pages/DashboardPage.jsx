import { useState, useEffect } from 'react'
import { useNavigate } from 'react-router-dom'
import {
  Typography, Grid, Card, CardContent, CardActionArea, Chip, Box,
} from '@mui/material'
import { requestService } from '../services/api'
import { useAuth } from '../context/AuthContext'

const statusColors = {
  OPEN: 'success',
  NEGOTIATING: 'warning',
  CLOSED: 'default',
}

export default function DashboardPage() {
  const { user } = useAuth()
  const navigate = useNavigate()
  const [requests, setRequests] = useState([])

  useEffect(() => {
    requestService.getAll().then((res) => setRequests(res.data)).catch(() => {})
  }, [])

  const stats = {
    total: requests.length,
    open: requests.filter((r) => r.status === 'OPEN').length,
    negotiating: requests.filter((r) => r.status === 'NEGOTIATING').length,
    closed: requests.filter((r) => r.status === 'CLOSED').length,
  }

  return (
    <Box>
      <Typography variant="h4" mb={3}>
        Bienvenido, {user?.name}
      </Typography>

      <Grid container spacing={3} mb={4}>
        {[
          { label: 'Total', value: stats.total, color: 'primary' },
          { label: 'Abiertas', value: stats.open, color: 'success' },
          { label: 'En Negociación', value: stats.negotiating, color: 'warning' },
          { label: 'Cerradas', value: stats.closed, color: 'default' },
        ].map((stat) => (
          <Grid size={{ xs: 6, md: 3 }} key={stat.label}>
            <Card>
              <CardContent>
                <Typography color="textSecondary" variant="body2">{stat.label}</Typography>
                <Typography variant="h4">{stat.value}</Typography>
              </CardContent>
            </Card>
          </Grid>
        ))}
      </Grid>

      <Typography variant="h5" mb={2}>Solicitudes Recientes</Typography>
      <Grid container spacing={2}>
        {requests.slice(0, 6).map((req) => (
          <Grid size={{ xs: 12, sm: 6, md: 4 }} key={req.id}>
            <Card>
              <CardActionArea onClick={() => navigate(`/requests/${req.id}`)}>
                <CardContent>
                  <Box display="flex" justifyContent="space-between" alignItems="center" mb={1}>
                    <Typography variant="h6" noWrap>{req.title}</Typography>
                    <Chip label={req.status} color={statusColors[req.status]} size="small" />
                  </Box>
                  <Typography variant="body2" color="textSecondary">
                    Cantidad: {req.quantity} | Ofertas: {req.offers_count}
                  </Typography>
                </CardContent>
              </CardActionArea>
            </Card>
          </Grid>
        ))}
      </Grid>
    </Box>
  )
}
