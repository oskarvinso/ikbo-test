import { useState, useEffect } from 'react'
import { useNavigate } from 'react-router-dom'
import {
  Typography, Grid, Card, CardContent, CardActionArea, Chip, Box, Button,
} from '@mui/material'
import { Add } from '@mui/icons-material'
import { requestService } from '../services/api'
import { useAuth } from '../context/AuthContext'

const statusColors = { OPEN: 'success', NEGOTIATING: 'warning', CLOSED: 'default' }

export default function RequestsPage() {
  const { user } = useAuth()
  const navigate = useNavigate()
  const [requests, setRequests] = useState([])

  useEffect(() => {
    requestService.getAll().then((res) => setRequests(res.data)).catch(() => {})
  }, [])

  return (
    <Box>
      <Box display="flex" justifyContent="space-between" alignItems="center" mb={3}>
        <Typography variant="h4">Solicitudes</Typography>
        {user?.role === 'CLIENT' && (
          <Button variant="contained" startIcon={<Add />} onClick={() => navigate('/requests/new')}>
            Nueva Solicitud
          </Button>
        )}
      </Box>

      <Grid container spacing={2}>
        {requests.map((req) => (
          <Grid size={{ xs: 12, sm: 6, md: 4 }} key={req.id}>
            <Card>
              <CardActionArea onClick={() => navigate(`/requests/${req.id}`)}>
                <CardContent>
                  <Box display="flex" justifyContent="space-between" alignItems="center" mb={1}>
                    <Typography variant="h6" noWrap>{req.title}</Typography>
                    <Chip label={req.status} color={statusColors[req.status]} size="small" />
                  </Box>
                  <Typography variant="body2" color="textSecondary">
                    Cantidad: {req.quantity}
                  </Typography>
                  <Typography variant="body2" color="textSecondary">
                    Ofertas: {req.offers_count}
                  </Typography>
                  {req.client && (
                    <Typography variant="body2" color="textSecondary">
                      Cliente: {req.client.name}
                    </Typography>
                  )}
                </CardContent>
              </CardActionArea>
            </Card>
          </Grid>
        ))}
      </Grid>
    </Box>
  )
}
