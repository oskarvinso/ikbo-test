import { useState, useEffect } from 'react'
import { useParams, useNavigate } from 'react-router-dom'
import {
  Typography, Box, Card, CardContent, Chip, Button, Grid, TextField,
  Dialog, DialogTitle, DialogContent, DialogActions, Alert, Divider,
} from '@mui/material'
import { ArrowBack, Check, Close, SwapHoriz } from '@mui/icons-material'
import { requestService, offerService } from '../services/api'
import { useAuth } from '../context/AuthContext'

const statusColors = { OPEN: 'success', NEGOTIATING: 'warning', CLOSED: 'default' }
const offerStatusColors = { PENDING: 'warning', ACCEPTED: 'success', REJECTED: 'error', COUNTER: 'info' }

export default function RequestDetailPage() {
  const { id } = useParams()
  const { user } = useAuth()
  const navigate = useNavigate()
  const [request, setRequest] = useState(null)
  const [offerDialog, setOfferDialog] = useState(false)
  const [offerForm, setOfferForm] = useState({ price: '', comments: '' })
  const [counterDialog, setCounterDialog] = useState({ open: false, offerId: null })
  const [counterForm, setCounterForm] = useState({ price: '', message: '' })
  const [error, setError] = useState('')

  const loadRequest = () => {
    requestService.getById(id).then((res) => setRequest(res.data)).catch(() => setError('Error loading'))
  }

  useEffect(() => { loadRequest() }, [id])

  const handleCreateOffer = async () => {
    try {
      await offerService.create({
        request_id: parseInt(id),
        price: parseFloat(offerForm.price),
        comments: offerForm.comments,
      })
      setOfferDialog(false)
      setOfferForm({ price: '', comments: '' })
      loadRequest()
    } catch (err) {
      setError(err.response?.data?.error || 'Error creating offer')
    }
  }

  const handleAccept = async (offerId) => {
    try {
      await offerService.accept(offerId)
      loadRequest()
    } catch (err) {
      setError(err.response?.data?.error || 'Error')
    }
  }

  const handleReject = async (offerId) => {
    try {
      await offerService.reject(offerId)
      loadRequest()
    } catch (err) {
      setError(err.response?.data?.error || 'Error')
    }
  }

  const handleCounter = async () => {
    try {
      await offerService.counter(counterDialog.offerId, {
        price: parseFloat(counterForm.price),
        message: counterForm.message,
      })
      setCounterDialog({ open: false, offerId: null })
      setCounterForm({ price: '', message: '' })
      loadRequest()
    } catch (err) {
      setError(err.response?.data?.error || 'Error')
    }
  }

  if (!request) return <Typography>Cargando...</Typography>

  return (
    <Box>
      <Button startIcon={<ArrowBack />} onClick={() => navigate('/requests')} sx={{ mb: 2 }}>
        Volver
      </Button>

      {error && <Alert severity="error" sx={{ mb: 2 }} onClose={() => setError('')}>{error}</Alert>}

      <Card sx={{ mb: 3 }}>
        <CardContent>
          <Box display="flex" justifyContent="space-between" alignItems="center" mb={2}>
            <Typography variant="h4">{request.title}</Typography>
            <Chip label={request.status} color={statusColors[request.status]} />
          </Box>
          <Typography color="textSecondary" mb={1}>{request.description}</Typography>
          <Typography>Cantidad: {request.quantity}</Typography>
          {request.client && <Typography>Cliente: {request.client.name}</Typography>}
        </CardContent>
      </Card>

      <Box display="flex" justifyContent="space-between" alignItems="center" mb={2}>
        <Typography variant="h5">Ofertas ({request.offers?.length || 0})</Typography>
        {user?.role === 'SUPPLIER' && request.status !== 'CLOSED' && (
          <Button variant="contained" onClick={() => setOfferDialog(true)}>
            Hacer Oferta
          </Button>
        )}
      </Box>

      <Grid container spacing={2}>
        {request.offers?.map((offer) => (
          <Grid size={{ xs: 12, md: 6 }} key={offer.id}>
            <Card>
              <CardContent>
                <Box display="flex" justifyContent="space-between" alignItems="center" mb={1}>
                  <Typography variant="h6">
                    ${offer.price} - {offer.supplier?.name || 'Proveedor'}
                  </Typography>
                  <Chip label={offer.status} color={offerStatusColors[offer.status]} size="small" />
                </Box>
                {offer.comments && <Typography color="textSecondary">{offer.comments}</Typography>}

                {offer.counter_offers?.length > 0 && (
                  <Box mt={1}>
                    <Divider sx={{ my: 1 }} />
                    <Typography variant="body2" fontWeight="bold">Contraofertas:</Typography>
                    {offer.counter_offers.map((co) => (
                      <Typography key={co.id} variant="body2" color="info.main">
                        ${co.price} - {co.message}
                      </Typography>
                    ))}
                  </Box>
                )}

                {user?.role === 'CLIENT' && offer.status === 'PENDING' && (
                  <Box display="flex" gap={1} mt={2}>
                    <Button size="small" variant="contained" color="success"
                      startIcon={<Check />} onClick={() => handleAccept(offer.id)}>
                      Aceptar
                    </Button>
                    <Button size="small" variant="contained" color="info"
                      startIcon={<SwapHoriz />}
                      onClick={() => setCounterDialog({ open: true, offerId: offer.id })}>
                      Contraoferta
                    </Button>
                    <Button size="small" variant="contained" color="error"
                      startIcon={<Close />} onClick={() => handleReject(offer.id)}>
                      Rechazar
                    </Button>
                  </Box>
                )}
              </CardContent>
            </Card>
          </Grid>
        ))}
      </Grid>

      {/* Create Offer Dialog */}
      <Dialog open={offerDialog} onClose={() => setOfferDialog(false)} fullWidth>
        <DialogTitle>Hacer Oferta</DialogTitle>
        <DialogContent>
          <TextField fullWidth label="Precio" type="number" value={offerForm.price}
            onChange={(e) => setOfferForm({ ...offerForm, price: e.target.value })} margin="normal" />
          <TextField fullWidth label="Comentarios" value={offerForm.comments}
            onChange={(e) => setOfferForm({ ...offerForm, comments: e.target.value })}
            margin="normal" multiline rows={2} />
        </DialogContent>
        <DialogActions>
          <Button onClick={() => setOfferDialog(false)}>Cancelar</Button>
          <Button variant="contained" onClick={handleCreateOffer}>Enviar</Button>
        </DialogActions>
      </Dialog>

      {/* Counter Offer Dialog */}
      <Dialog open={counterDialog.open}
        onClose={() => setCounterDialog({ open: false, offerId: null })} fullWidth>
        <DialogTitle>Contraoferta</DialogTitle>
        <DialogContent>
          <TextField fullWidth label="Precio contraoferta" type="number" value={counterForm.price}
            onChange={(e) => setCounterForm({ ...counterForm, price: e.target.value })} margin="normal" />
          <TextField fullWidth label="Mensaje" value={counterForm.message}
            onChange={(e) => setCounterForm({ ...counterForm, message: e.target.value })}
            margin="normal" multiline rows={2} />
        </DialogContent>
        <DialogActions>
          <Button onClick={() => setCounterDialog({ open: false, offerId: null })}>Cancelar</Button>
          <Button variant="contained" onClick={handleCounter}>Enviar</Button>
        </DialogActions>
      </Dialog>
    </Box>
  )
}
