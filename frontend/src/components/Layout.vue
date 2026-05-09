<template>
  <div class="app-layout">
    <!-- 侧边栏 -->
    <aside :class="['sidebar', { 'is-collapsed': isCollapsed }]">
      <!-- Logo -->
      <div class="sidebar-logo">
        <div class="logo-icon">
          <svg viewBox="0 0 32 32" fill="none">
            <path d="M16 3C16 3 5 10 5 20C5 25.523 9.916 30 16 30C22.084 30 27 25.523 27 20C27 10 16 3 16 3Z" fill="url(#sbarGrad)" />
            <path d="M16 11C16 11 9 16 9 22C9 24.761 12.239 27 16 27C19.761 27 23 24.761 23 22C23 16 16 11 16 11Z" fill="rgba(255,255,255,0.25)" />
            <circle cx="16" cy="20" r="2.5" fill="white" />
            <defs>
              <linearGradient id="sbarGrad" x1="5" y1="3" x2="27" y2="30">
                <stop stop-color="#34d399"/>
                <stop offset="1" stop-color="#059669"/>
              </linearGradient>
            </defs>
          </svg>
        </div>
        <transition name="label-fade">
          <div v-if="!isCollapsed" class="logo-text">
            <span class="logo-name">CropGuard</span>
            <span class="logo-tagline">病虫害监测</span>
          </div>
        </transition>
      </div>

      <!-- 导航 -->
      <nav class="sidebar-nav">
        <div class="nav-group" v-for="group in navGroups" :key="group.label">
          <transition name="label-fade">
            <div v-if="!isCollapsed" class="nav-group-label">{{ group.label }}</div>
          </transition>
          <router-link
            v-for="item in group.items"
            :key="item.path"
            :to="item.path"
            class="nav-item"
            :class="{ 'is-active': activeMenu === item.path }"
          >
            <div class="nav-icon">
              <component :is="item.icon" />
            </div>
            <transition name="label-fade">
              <span v-if="!isCollapsed" class="nav-text">{{ item.label }}</span>
            </transition>
          </router-link>
        </div>
      </nav>

      <!-- 底部用户信息 -->
      <div class="sidebar-footer">
        <div class="user-card" @click="router.push('/center')">
          <div class="user-avatar">
            <span>{{ userStore.userInfo?.username?.charAt(0).toUpperCase() }}</span>
          </div>
          <transition name="label-fade">
            <div v-if="!isCollapsed" class="user-info">
              <span class="user-name">{{ userStore.userInfo?.username }}</span>
              <span class="user-role">{{ userStore.userInfo?.role === 'admin' ? '管理员' : '普通用户' }}</span>
            </div>
          </transition>
        </div>
      </div>
    </aside>

    <!-- 主体区域 -->
    <div class="main-area">
      <!-- 顶部栏 -->
      <header class="topbar">
        <div class="topbar-left">
          <button class="collapse-btn" @click="isCollapsed = !isCollapsed">
            <el-icon :size="20">
              <Fold v-if="!isCollapsed" />
              <Expand v-else />
            </el-icon>
          </button>
          <div class="breadcrumb">
            <span class="bc-home">首页</span>
            <span class="bc-sep">/</span>
            <span class="bc-current">{{ currentTitle }}</span>
          </div>
        </div>

        <div class="topbar-right">
          <!-- 通知按钮 -->
          <div class="notif-btn" @click="router.push('/notifications')">
            <el-badge :value="unreadCount" :hidden="unreadCount === 0" :max="99">
              <el-icon :size="20"><Bell /></el-icon>
            </el-badge>
          </div>

          <div class="topbar-date">
            <el-icon><Calendar /></el-icon>
            <span>{{ currentDate }}</span>
          </div>

          <el-dropdown trigger="click" placement="bottom-end">
            <div class="user-menu">
              <div class="user-avatar-sm">
                <span>{{ userStore.userInfo?.username?.charAt(0).toUpperCase() }}</span>
              </div>
              <span class="user-menu-name">{{ userStore.userInfo?.username }}</span>
              <el-icon><ArrowDown /></el-icon>
            </div>
            <template #dropdown>
              <el-dropdown-menu class="user-dropdown">
                <el-dropdown-item @click="router.push('/center')">
                  <el-icon><User /></el-icon>
                  个人中心
                </el-dropdown-item>
                <el-dropdown-item divided @click="handleLogout">
                  <el-icon><SwitchButton /></el-icon>
                  退出登录
                </el-dropdown-item>
              </el-dropdown-menu>
            </template>
          </el-dropdown>
        </div>
      </header>

      <!-- 页面内容 -->
      <main class="main-content">
        <router-view v-slot="{ Component }">
          <transition name="page-fade" mode="out-in">
            <component :is="Component" />
          </transition>
        </router-view>
      </main>
    </div>
  </div>
</template>

<script setup lang="ts">
import { ref, computed, onMounted, markRaw } from 'vue'
import { useRouter, useRoute } from 'vue-router'
import { useUserStore } from '@/stores/user'
import {
  Odometer, Upload, List, Reading,
  DataAnalysis, ChatDotRound, User,
  Fold, Expand, ArrowDown, SwitchButton, Calendar,
  Bell, FirstAidKit, TrendCharts, MapLocation,
  Message, Star, Document
} from '@element-plus/icons-vue'

const router = useRouter()
const route = useRoute()
const userStore = useUserStore()

const isCollapsed = ref(false)
const activeMenu = computed(() => route.path)

const menuTitles: Record<string, string> = {
  '/dashboard': '首页仪表盘', '/detect': '病虫害识别', '/history': '历史记录',
  '/knowledge': '病害知识库', '/analysis': '数据分析', '/feedback': '反馈纠错',
  '/alerts': '病虫害预警', '/pesticides': '用药推荐', '/yields': '产量记录',
  '/calendar': '农事日历', '/fields': '地块管理', '/notifications': '消息通知',
  '/favorites': '我的收藏', '/logs': '操作日志',
  '/users': '用户管理', '/center': '个人中心'
}
const currentTitle = computed(() => menuTitles[route.path] || '')

const currentDate = ref('')
function updateDate() {
  const now = new Date()
  currentDate.value = now.toLocaleDateString('zh-CN', { year: 'numeric', month: 'long', day: 'numeric' })
}

const navGroups = computed(() => [
  {
    label: '智能识别',
    items: [
      { path: '/dashboard', label: '首页仪表盘', icon: markRaw(Odometer) },
      { path: '/detect', label: '病虫害识别', icon: markRaw(Upload) },
      { path: '/history', label: '历史记录', icon: markRaw(List) },
    ]
  },
  {
    label: '分析与预警',
    items: [
      { path: '/knowledge', label: '病害知识库', icon: markRaw(Reading) },
      { path: '/alerts', label: '病虫害预警', icon: markRaw(Bell) },
      { path: '/analysis', label: '数据分析', icon: markRaw(TrendCharts) },
    ]
  },
  {
    label: '生产管理',
    items: [
      { path: '/pesticides', label: '用药推荐', icon: markRaw(FirstAidKit) },
      { path: '/yields', label: '产量记录', icon: markRaw(TrendCharts) },
      { path: '/calendar', label: '农事日历', icon: markRaw(Calendar) },
      { path: '/fields', label: '地块管理', icon: markRaw(MapLocation) },
    ]
  },
  {
    label: '个人空间',
    items: [
      { path: '/notifications', label: '消息通知', icon: markRaw(Message) },
      { path: '/feedback', label: '反馈纠错', icon: markRaw(ChatDotRound) },
      { path: '/favorites', label: '我的收藏', icon: markRaw(Star) },
    ]
  },
  {
    label: '系统',
    items: userStore.userInfo?.role === 'admin'
      ? [
        { path: '/users', label: '用户管理', icon: markRaw(User) },
        { path: '/logs', label: '操作日志', icon: markRaw(Document) },
      ]
      : []
  }
])

const unreadCount = ref(0)

function handleLogout() {
  userStore.logout()
}

onMounted(() => {
  userStore.initUser()
  updateDate()
  fetchUnreadCount()
})

async function fetchUnreadCount() {
  try {
    const { notificationApi } = await import('@/api/notification')
    const res = await notificationApi.getList({ page_size: 1 })
    unreadCount.value = res.unread
  } catch {}
}
</script>

<style scoped>
.app-layout {
  display: flex;
  min-height: 100vh;
  background: #f0f2f5;
}

/* ===== 侧边栏 ===== */
.sidebar {
  width: 240px;
  background: linear-gradient(180deg, #0a1f12 0%, #0d2818 100%);
  display: flex;
  flex-direction: column;
  position: fixed;
  top: 0;
  left: 0;
  bottom: 0;
  z-index: 100;
  transition: width 0.3s cubic-bezier(0.4, 0, 0.2, 1);
  box-shadow: 4px 0 24px rgba(0,0,0,0.2);
  overflow: hidden;
}

.sidebar::before {
  content: '';
  position: absolute;
  top: 0;
  right: 0;
  bottom: 0;
  width: 1px;
  background: linear-gradient(180deg, transparent, rgba(52,211,153,0.15), transparent);
}

.sidebar.is-collapsed { width: 72px; }

/* Logo */
.sidebar-logo {
  height: 72px;
  display: flex;
  align-items: center;
  gap: 14px;
  padding: 0 20px;
  border-bottom: 1px solid rgba(255,255,255,0.06);
  flex-shrink: 0;
  overflow: hidden;
}

.logo-icon {
  width: 40px;
  height: 40px;
  flex-shrink: 0;
  background: rgba(16,185,129,0.1);
  border: 1px solid rgba(52,211,153,0.2);
  border-radius: 12px;
  display: flex;
  align-items: center;
  justify-content: center;
  padding: 6px;
}

.logo-icon svg { width: 100%; height: 100%; }

.logo-text {
  display: flex;
  flex-direction: column;
  overflow: hidden;
  white-space: nowrap;
}

.logo-name {
  font-size: 15px;
  font-weight: 800;
  color: white;
  letter-spacing: 0.5px;
}

.logo-tagline {
  font-size: 11px;
  color: rgba(52,211,153,0.6);
  letter-spacing: 1px;
}

/* 导航 */
.sidebar-nav {
  flex: 1;
  padding: 16px 10px;
  overflow-y: auto;
  overflow-x: hidden;
  display: flex;
  flex-direction: column;
  gap: 20px;
}

.nav-group {
  display: flex;
  flex-direction: column;
  gap: 3px;
}

.nav-group-label {
  font-size: 10px;
  font-weight: 700;
  color: rgba(255,255,255,0.25);
  text-transform: uppercase;
  letter-spacing: 1.5px;
  padding: 0 12px;
  margin-bottom: 6px;
  white-space: nowrap;
}

.nav-item {
  display: flex;
  align-items: center;
  gap: 12px;
  padding: 11px 12px;
  border-radius: 10px;
  color: rgba(255,255,255,0.5);
  text-decoration: none;
  transition: all 0.2s;
  cursor: pointer;
  white-space: nowrap;
  overflow: hidden;
}

.nav-item:hover {
  background: rgba(255,255,255,0.06);
  color: rgba(255,255,255,0.8);
}

.nav-item.is-active {
  background: linear-gradient(90deg, rgba(16,185,129,0.2), rgba(16,185,129,0.08));
  color: #34d399;
  border-left: 2px solid #34d399;
}

.nav-icon {
  width: 22px;
  height: 22px;
  flex-shrink: 0;
  display: flex;
  align-items: center;
  justify-content: center;
}

.nav-text {
  font-size: 14px;
  font-weight: 500;
  flex: 1;
}

/* 底部用户 */
.sidebar-footer {
  padding: 12px 10px;
  border-top: 1px solid rgba(255,255,255,0.06);
  flex-shrink: 0;
}

.user-card {
  display: flex;
  align-items: center;
  gap: 12px;
  padding: 10px 12px;
  border-radius: 10px;
  cursor: pointer;
  transition: all 0.2s;
  overflow: hidden;
}

.user-card:hover {
  background: rgba(255,255,255,0.06);
}

.user-avatar {
  width: 36px;
  height: 36px;
  background: linear-gradient(135deg, #10b981, #059669);
  border-radius: 10px;
  display: flex;
  align-items: center;
  justify-content: center;
  flex-shrink: 0;
  box-shadow: 0 4px 12px rgba(16,185,129,0.3);
}

.user-avatar span {
  font-size: 14px;
  font-weight: 800;
  color: white;
}

.user-info {
  display: flex;
  flex-direction: column;
  overflow: hidden;
  white-space: nowrap;
}

.user-name {
  font-size: 13px;
  font-weight: 600;
  color: white;
}

.user-role {
  font-size: 11px;
  color: rgba(52,211,153,0.6);
}

/* ===== 主体区域 ===== */
.main-area {
  flex: 1;
  margin-left: 240px;
  display: flex;
  flex-direction: column;
  min-height: 100vh;
  transition: margin-left 0.3s cubic-bezier(0.4, 0, 0.2, 1);
}

.sidebar.is-collapsed ~ .main-area {
  margin-left: 72px;
}

/* 顶部栏 */
.topbar {
  height: 64px;
  background: white;
  border-bottom: 1px solid rgba(0,0,0,0.06);
  display: flex;
  align-items: center;
  justify-content: space-between;
  padding: 0 28px;
  position: sticky;
  top: 0;
  z-index: 50;
  backdrop-filter: blur(12px);
}

.topbar-left {
  display: flex;
  align-items: center;
  gap: 20px;
}

.collapse-btn {
  width: 36px;
  height: 36px;
  border: none;
  background: transparent;
  border-radius: 8px;
  cursor: pointer;
  display: flex;
  align-items: center;
  justify-content: center;
  color: #6b7280;
  transition: all 0.2s;
}

.collapse-btn:hover {
  background: #f3f4f6;
  color: #1f2937;
}

.breadcrumb {
  display: flex;
  align-items: center;
  gap: 8px;
  font-size: 14px;
}

.bc-home { color: #9ca3af; }
.bc-sep { color: #d1d5db; }
.bc-current { color: #1f2937; font-weight: 600; }

.topbar-right {
  display: flex;
  align-items: center;
  gap: 16px;
}

.topbar-date {
  display: flex;
  align-items: center;
  gap: 6px;
  font-size: 13px;
  color: #9ca3af;
  background: #f9fafb;
  padding: 6px 12px;
  border-radius: 8px;
}

.notif-btn {
  width: 36px;
  height: 36px;
  border-radius: 8px;
  display: flex;
  align-items: center;
  justify-content: center;
  cursor: pointer;
  transition: all 0.2s;
  color: #6b7280;
  position: relative;
}

.notif-btn:hover {
  background: #f3f4f6;
  color: #10b981;
}

.user-menu {
  display: flex;
  align-items: center;
  gap: 8px;
  cursor: pointer;
  padding: 6px 10px;
  border-radius: 10px;
  transition: all 0.2s;
}

.user-menu:hover { background: #f3f4f6; }

.user-avatar-sm {
  width: 32px;
  height: 32px;
  background: linear-gradient(135deg, #10b981, #059669);
  border-radius: 8px;
  display: flex;
  align-items: center;
  justify-content: center;
}

.user-avatar-sm span {
  font-size: 13px;
  font-weight: 700;
  color: white;
}

.user-menu-name {
  font-size: 14px;
  font-weight: 500;
  color: #1f2937;
}

.user-dropdown :deep(.el-dropdown-menu__item) {
  display: flex;
  align-items: center;
  gap: 8px;
  font-size: 14px;
  padding: 10px 20px;
}

/* 内容区 */
.main-content {
  flex: 1;
  padding: 20px;
  background: #f0f2f5;
  overflow-y: auto;
  min-height: 0;
}

/* 过渡动画 */
.label-fade-enter-active,
.label-fade-leave-active {
  transition: opacity 0.2s;
}
.label-fade-enter-from,
.label-fade-leave-to {
  opacity: 0;
}

.page-fade-enter-active,
.page-fade-leave-active {
  transition: opacity 0.2s ease, transform 0.2s ease;
}
.page-fade-enter-from {
  opacity: 0;
  transform: translateY(8px);
}
.page-fade-leave-to {
  opacity: 0;
  transform: translateY(-8px);
}
</style>
