import { createRouter, createWebHistory } from 'vue-router'
import { useUserStore } from '@/stores/user'

const router = createRouter({
  history: createWebHistory(),
  routes: [
    {
      path: '/login',
      name: 'Login',
      component: () => import('@/views/Login.vue'),
      meta: { title: '登录', requiresAuth: false }
    },
    {
      path: '/register',
      name: 'Register',
      component: () => import('@/views/Register.vue'),
      meta: { title: '注册', requiresAuth: false }
    },
    {
      path: '/',
      component: () => import('@/components/Layout.vue'),
      redirect: '/dashboard',
      meta: { requiresAuth: true },
      children: [
        { path: 'dashboard', name: 'Dashboard', component: () => import('@/views/Dashboard.vue'), meta: { title: '首页仪表盘', icon: 'Odometer' } },
        { path: 'detect', name: 'Detect', component: () => import('@/views/DiseaseDetect.vue'), meta: { title: '病虫害识别', icon: 'Upload' } },
        { path: 'history', name: 'History', component: () => import('@/views/HistoryRecord.vue'), meta: { title: '历史记录', icon: 'List' } },
        { path: 'knowledge', name: 'Knowledge', component: () => import('@/views/DiseaseKnowledge.vue'), meta: { title: '病害知识库', icon: 'Reading' } },
        { path: 'analysis', name: 'Analysis', component: () => import('@/views/DataAnalysis.vue'), meta: { title: '数据分析', icon: 'DataAnalysis' } },
        { path: 'feedback', name: 'Feedback', component: () => import('@/views/Feedback.vue'), meta: { title: '反馈纠错', icon: 'ChatDotRound' } },
        { path: 'alerts', name: 'Alerts', component: () => import('@/views/Alerts.vue'), meta: { title: '病虫害预警', icon: 'Bell' } },
        { path: 'pesticides', name: 'Pesticides', component: () => import('@/views/Pesticides.vue'), meta: { title: '用药推荐', icon: 'FirstAidKit' } },
        { path: 'yields', name: 'Yields', component: () => import('@/views/Yields.vue'), meta: { title: '产量记录', icon: 'TrendCharts' } },
        { path: 'calendar', name: 'Calendar', component: () => import('@/views/Calendar.vue'), meta: { title: '农事日历', icon: 'Calendar' } },
        { path: 'fields', name: 'Fields', component: () => import('@/views/Fields.vue'), meta: { title: '地块管理', icon: 'MapLocation' } },
        { path: 'notifications', name: 'Notifications', component: () => import('@/views/Notifications.vue'), meta: { title: '消息通知', icon: 'Message' } },
        { path: 'favorites', name: 'Favorites', component: () => import('@/views/Favorites.vue'), meta: { title: '我的收藏', icon: 'Star' } },
        { path: 'logs', name: 'Logs', component: () => import('@/views/Logs.vue'), meta: { title: '操作日志', icon: 'Document', requiresAdmin: true } },
        { path: 'users', name: 'Users', component: () => import('@/views/UserManage.vue'), meta: { title: '用户管理', icon: 'User', requiresAdmin: true } },
        { path: 'center', name: 'Center', component: () => import('@/views/UserCenter.vue'), meta: { title: '个人中心', icon: 'UserFilled' } }
      ]
    },
    {
      path: '/:pathMatch(.*)*',
      redirect: '/login'
    }
  ]
})

router.beforeEach((to) => {
  document.title = `${to.meta.title || '系统'} - AI农作物病虫害识别系统`
  // useUserStore() is called HERE — inside the guard, after Pinia is installed.
  const userStore = useUserStore()
  const token = localStorage.getItem('token')

  if (to.meta.requiresAuth !== false) {
    if (!token) return { name: 'Login' }
    if (to.meta.requiresAdmin && userStore.userInfo?.role !== 'admin') return { name: 'Dashboard' }
  }
  if ((to.path === '/login' || to.path === '/register') && token) return { name: 'Dashboard' }
})

export default router
