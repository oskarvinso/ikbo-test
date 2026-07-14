import { useState } from 'react'
import {
  Dialog, DialogTitle, DialogContent, DialogActions, TextField, Button,
} from '@mui/material'

export default function CounterOfferModal({ open, onClose, onSubmit }) {
  const [price, setPrice] = useState('')
  const [message, setMessage] = useState('')

  const handleSubmit = () => {
    onSubmit({ price: parseFloat(price), message })
    setPrice('')
    setMessage('')
  }

  return (
    <Dialog open={open} onClose={onClose} fullWidth>
      <DialogTitle>Contraoferta</DialogTitle>
      <DialogContent>
        <TextField fullWidth label="Precio contraoferta" type="number" value={price}
          onChange={(e) => setPrice(e.target.value)} margin="normal" />
        <TextField fullWidth label="Mensaje" value={message}
          onChange={(e) => setMessage(e.target.value)} margin="normal" multiline rows={2} />
      </DialogContent>
      <DialogActions>
        <Button onClick={onClose}>Cancelar</Button>
        <Button variant="contained" onClick={handleSubmit} disabled={!price}>Enviar</Button>
      </DialogActions>
    </Dialog>
  )
}
