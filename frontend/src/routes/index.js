export const routes = {
  LOGIN: '/login',
  REGISTER: '/register',
  DASHBOARD: '/',
  REQUESTS: '/requests',
  NEW_REQUEST: '/requests/new',
  REQUEST_DETAIL: '/requests/:id',
  OFFERS: '/offers',
}

export const apiRoutes = {
  AUTH: {
    REGISTER: '/auth/register',
    LOGIN: '/auth/login',
    PROFILE: '/auth/profile',
  },
  REQUESTS: {
    BASE: '/requests',
    BY_ID: (id) => `/requests/${id}`,
  },
  OFFERS: {
    BASE: '/offers',
    BY_ID: (id) => `/offers/${id}`,
    ACCEPT: (id) => `/offers/${id}/accept`,
    REJECT: (id) => `/offers/${id}/reject`,
    COUNTER: (id) => `/offers/${id}/counter`,
  },
}
