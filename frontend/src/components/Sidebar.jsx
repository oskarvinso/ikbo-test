import { Drawer, List, ListItemButton, ListItemIcon, ListItemText, Toolbar, Divider, Box, Typography } from '@mui/material'
import { useNavigate, useLocation } from 'react-router-dom'
import { Dashboard, ShoppingCart, Add, Offer } from '@mui/icons-material'
import { useAuth } from '../context/AuthContext'

const DRAWER_WIDTH = 240

export default function Sidebar() {
  const { user } = useAuth()
  const navigate = useNavigate()
  const location = useLocation()

  const items = [
    { text: 'Dashboard', icon: <Dashboard />, path: '/' },
    { text: 'Mis Solicitudes', icon: <ShoppingCart />, path: '/requests' },
    { text: 'Nueva Solicitud', icon: <Add />, path: '/requests/new', roles: ['CLIENT'] },
    { text: 'Ofertas', icon: <Offer />, path: '/offers' },
  ].filter((item) => !item.roles || item.roles.includes(user?.role))

  return (
    <Drawer variant="permanent" sx={{
      width: DRAWER_WIDTH,
      flexShrink: 0,
      '& .MuiDrawer-paper': { width: DRAWER_WIDTH, boxSizing: 'border-box' },
    }}>
      <Toolbar />
      <Box sx={{ p: 2 }}>
        <Typography variant="h6" fontWeight="bold" color="primary">ProductRequests</Typography>
      </Box>
      <Divider />
      <List>
        {items.map((item) => (
          <ListItemButton key={item.path} selected={location.pathname === item.path}
            onClick={() => navigate(item.path)}>
            <ListItemIcon>{item.icon}</ListItemIcon>
            <ListItemText primary={item.text} />
          </ListItemButton>
        ))}
      </List>
    </Drawer>
  )
}
