import { defineStore } from 'pinia'
import { ref, computed } from 'vue'
import { authApi, type UserInfo } from '@/api/auth'

export const useUserStore = defineStore('user', () => {
  const token = ref<string | null>(localStorage.getItem('token'))
  const userInfo = ref<UserInfo | null>(null)

  const isLoggedIn = computed(() => !!token.value)
  const isAdmin = computed(() => userInfo.value?.role === 'admin')

  async function login(username: string, password: string) {
    const res = await authApi.login({ username, password })
    token.value = res.access_token
    userInfo.value = res.user
    localStorage.setItem('token', res.access_token)
    localStorage.setItem('user', JSON.stringify(res.user))
    return res
  }

  async function register(username: string, password: string, phone?: string) {
    const res = await authApi.register({ username, password, phone })
    token.value = res.access_token
    userInfo.value = res.user
    localStorage.setItem('token', res.access_token)
    localStorage.setItem('user', JSON.stringify(res.user))
    return res
  }

  async function fetchUserInfo() {
    if (!token.value) return
    try {
      const res = await authApi.getUserInfo()
      userInfo.value = res
      localStorage.setItem('user', JSON.stringify(res))
    } catch {
      logout()
    }
  }

  async function logout() {
    token.value = null
    userInfo.value = null
    localStorage.removeItem('token')
    localStorage.removeItem('user')
    const { default: router } = await import('@/router')
    router.push('/login')
  }

  function initUser() {
    const storedUser = localStorage.getItem('user')
    if (storedUser) {
      try { userInfo.value = JSON.parse(storedUser) }
      catch { localStorage.removeItem('user') }
    }
    const tok = localStorage.getItem('token')
    if (tok) {
      try {
        const payload = JSON.parse(atob(tok.split('.')[1]))
        if (typeof payload.sub === 'number') {
          localStorage.removeItem('token')
          localStorage.removeItem('user')
          token.value = null
          userInfo.value = null
        }
      } catch {
        localStorage.removeItem('token')
        localStorage.removeItem('user')
        token.value = null
      }
    }
  }

  return {
    token, userInfo, isLoggedIn, isAdmin,
    login, register, fetchUserInfo, logout, initUser
  }
})
