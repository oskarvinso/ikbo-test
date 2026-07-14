import { Card, CardActionArea, CardContent, Typography, Chip, Box } from '@mui/material'
import { useNavigate } from 'react-router-dom'

const statusColors = { OPEN: 'success', NEGOTIATING: 'warning', CLOSED: 'default' }

export default function RequestCard({ request }) {
  const navigate = useNavigate()

  return (
    <Card>
      <CardActionArea onClick={() => navigate(`/requests/${request.id}`)}>
        <CardContent>
          <Box display="flex" justifyContent="space-between" alignItems="center" mb={1}>
            <Typography variant="h6" noWrap>{request.title}</Typography>
            <Chip label={request.status} color={statusColors[request.status]} size="small" />
          </Box>
          <Typography variant="body2" color="textSecondary">
            Cantidad: {request.quantity} | Ofertas: {request.offers_count}
          </Typography>
        </CardContent>
      </CardActionArea>
    </Card>
  )
}
