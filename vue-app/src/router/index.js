import { createRouter, createWebHistory } from 'vue-router'
import OverviewView from '../views/OverviewView.vue'
import FundamentalView from '../views/FundamentalView.vue'
import PortfolioView from '../views/PortfolioView.vue'

const routes = [
  { path: '/', name: 'overview', component: OverviewView },
  { path: '/fundamental', name: 'fundamental', component: FundamentalView },
  { path: '/portfolio', name: 'portfolio', component: PortfolioView },
]

export default createRouter({
  history: createWebHistory(),
  routes,
})
