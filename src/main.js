import { createApp } from 'vue'
import { createRouter, createWebHashHistory } from 'vue-router'
import { createPinia } from 'pinia'
import ElementPlus from 'element-plus'
import 'element-plus/dist/index.css'
import App from './App.vue'
import './styles/index.css'

// 路由配置
const routes = [
  {
    path: '/',
    name: 'Home',
    component: () => import('./views/Home.vue')
  },
  {
    path: '/calculator',
    name: 'Calculator',
    component: () => import('./views/Calculator.vue'),
    children: [
      {
        path: '',
        redirect: '/calculator/basic'
      },
      {
        path: 'basic',
        name: 'BasicCalculator',
        component: () => import('./components/calculators/BasicCalculator.vue')
      },
      {
        path: 'advanced',
        name: 'AdvancedCalculator',
        component: () => import('./components/calculators/AdvancedCalculator.vue')
      },
      {
        path: 'statistics',
        name: 'StatisticsCalculator',
        component: () => import('./components/calculators/StatisticsCalculator.vue')
      },
      {
        path: 'calculus',
        name: 'CalculusCalculator',
        component: () => import('./components/calculators/CalculusCalculator.vue')
      },
      {
        path: 'linear-algebra',
        name: 'LinearAlgebraCalculator',
        component: () => import('./components/calculators/LinearAlgebraCalculator.vue')
      },
      {
        path: 'number-theory',
        name: 'NumberTheoryCalculator',
        component: () => import('./components/calculators/NumberTheoryCalculator.vue')
      }
    ]
  },
  {
    path: '/visualization',
    name: 'Visualization',
    component: () => import('./views/Visualization.vue'),
    children: [
      {
        path: '',
        redirect: '/visualization/function'
      },
      {
        path: 'function',
        name: 'FunctionPlot',
        component: () => import('./components/visualization/FunctionPlot.vue')
      },
      {
        path: 'geometry',
        name: 'GeometryPlot',
        component: () => import('./components/visualization/GeometryPlot.vue')
      },
      {
        path: 'statistics',
        name: 'StatisticsPlot',
        component: () => import('./components/visualization/StatisticsPlot.vue')
      },
      {
        path: '3d',
        name: 'ThreeDPlot',
        component: () => import('./components/visualization/ThreeDPlot.vue')
      }
    ]
  }
]

const router = createRouter({
  history: createWebHashHistory(),
  routes
})

const pinia = createPinia()
const app = createApp(App)

app.use(router)
app.use(pinia)
app.use(ElementPlus)

app.mount('#app')