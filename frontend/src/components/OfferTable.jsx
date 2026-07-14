import {
  Table, TableBody, TableCell, TableContainer, TableHead, TableRow,
  Paper, Chip, Button, Box,
} from '@mui/material'
import { Check, Close, SwapHoriz } from '@mui/icons-material'

const statusColors = { PENDING: 'warning', ACCEPTED: 'success', REJECTED: 'error', COUNTER: 'info' }

export default function OfferTable({ offers, onAccept, onReject, onCounter, showActions = false }) {
  return (
    <TableContainer component={Paper}>
      <Table>
        <TableHead>
          <TableRow>
            <TableCell>Proveedor</TableCell>
            <TableCell>Precio</TableCell>
            <TableCell>Estado</TableCell>
            <TableCell>Comentarios</TableCell>
            {showActions && <TableCell>Acciones</TableCell>}
          </TableRow>
        </TableHead>
        <TableBody>
          {offers.map((offer) => (
            <TableRow key={offer.id}>
              <TableCell>{offer.supplier?.name || 'N/A'}</TableCell>
              <TableCell>${offer.price}</TableCell>
              <TableCell>
                <Chip label={offer.status} color={statusColors[offer.status]} size="small" />
              </TableCell>
              <TableCell>{offer.comments || '-'}</TableCell>
              {showActions && (
                <TableCell>
                  {offer.status === 'PENDING' && (
                    <Box display="flex" gap={1}>
                      <Button size="small" color="success" startIcon={<Check />}
                        onClick={() => onAccept(offer.id)}>Aceptar</Button>
                      <Button size="small" color="info" startIcon={<SwapHoriz />}
                        onClick={() => onCounter(offer.id)}>Contraoferta</Button>
                      <Button size="small" color="error" startIcon={<Close />}
                        onClick={() => onReject(offer.id)}>Rechazar</Button>
                    </Box>
                  )}
                </TableCell>
              )}
            </TableRow>
          ))}
        </TableBody>
      </Table>
    </TableContainer>
  )
}
