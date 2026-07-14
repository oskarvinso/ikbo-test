import { Card, CardContent, Typography, Chip, Box, Button } from '@mui/material'
import { Check, Close, SwapHoriz } from '@mui/icons-material'

const statusColors = { PENDING: 'warning', ACCEPTED: 'success', REJECTED: 'error', COUNTER: 'info' }

export default function OfferCard({ offer, onAccept, onReject, onCounter, showActions = false }) {
  return (
    <Card>
      <CardContent>
        <Box display="flex" justifyContent="space-between" alignItems="center" mb={1}>
          <Typography variant="h6">${offer.price}</Typography>
          <Chip label={offer.status} color={statusColors[offer.status]} size="small" />
        </Box>
        <Typography color="textSecondary">Proveedor: {offer.supplier?.name || 'N/A'}</Typography>
        {offer.comments && <Typography variant="body2" mt={1}>{offer.comments}</Typography>}

        {offer.counter_offers?.length > 0 && (
          <Box mt={1}>
            {offer.counter_offers.map((co) => (
              <Typography key={co.id} variant="body2" color="info.main">
                Contraoferta: ${co.price} - {co.message}
              </Typography>
            ))}
          </Box>
        )}

        {showActions && offer.status === 'PENDING' && (
          <Box display="flex" gap={1} mt={2}>
            <Button size="small" variant="contained" color="success" startIcon={<Check />}
              onClick={() => onAccept(offer.id)}>Aceptar</Button>
            <Button size="small" variant="contained" color="info" startIcon={<SwapHoriz />}
              onClick={() => onCounter(offer.id)}>Contraoferta</Button>
            <Button size="small" variant="contained" color="error" startIcon={<Close />}
              onClick={() => onReject(offer.id)}>Rechazar</Button>
          </Box>
        )}
      </CardContent>
    </Card>
  )
}
