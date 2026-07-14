import { useState, useEffect } from 'react'
import { useNavigate } from 'react-router-dom'
import {
  Typography, Box, Card, CardContent, Chip, Grid, Button,
} from '@mui/material'
import { offerService } from '../services/api'
import { useAuth } from '../context/AuthContext'

const offerStatusColors = { PENDING: 'warning', ACCEPTED: 'success', REJECTED: 'error', COUNTER: 'info' }

export default function OffersPage() {
  const { user } = useAuth()
  const navigate = useNavigate()
  const [offers, setOffers] = useState([])

  useEffect(() => {
    offerService.getAll().then((res) => setOffers(res.data)).catch(() => {})
  }, [])

  return (
    <Box>
      <Typography variant="h4" mb={3}>Ofertas</Typography>
      <Grid container spacing={2}>
        {offers.map((offer) => (
          <Grid size={{ xs: 12, md: 6 }} key={offer.id}>
            <Card>
              <CardContent>
                <Box display="flex" justifyContent="space-between" alignItems="center" mb={1}>
                  <Typography variant="h6">${offer.price}</Typography>
                  <Chip label={offer.status} color={offerStatusColors[offer.status]} size="small" />
                </Box>
                <Typography color="textSecondary" mb={1}>
                  Proveedor: {offer.supplier?.name || 'N/A'}
                </Typography>
                {offer.request && (
                  <Typography color="textSecondary" mb={1}>
                    Solicitud: {offer.request.title}
                  </Typography>
                )}
                {offer.comments && <Typography variant="body2">{offer.comments}</Typography>}
                <Button size="small" sx={{ mt: 1 }}
                  onClick={() => navigate(`/requests/${offer.request_id}`)}>
                  Ver solicitud
                </Button>
              </CardContent>
            </Card>
          </Grid>
        ))}
      </Grid>
    </Box>
  )
}
