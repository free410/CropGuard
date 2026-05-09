<template>
  <div class="notif-page">
    <!-- Hero 区域 -->
    <div class="hero-section">
      <div class="hero-bg"></div>
      <div class="hero-content">
        <div class="hero-icon">
          <svg viewBox="0 0 48 48" fill="none">
            <circle cx="24" cy="24" r="22" fill="rgba(255,255,255,0.15)" stroke="rgba(255,255,255,0.3)" stroke-width="1.5"/>
            <path d="M24 12C24 12 14 19 14 27C14 32.523 18.477 37 24 37C29.523 37 34 32.523 34 27C34 19 24 12 24 12Z" fill="rgba(255,255,255,0.2)" stroke="white" stroke-width="1.5"/>
            <path d="M20 27a4 4 0 018 0" stroke="white" stroke-width="2" stroke-linecap="round"/>
            <circle cx="24" cy="20" r="1.5" fill="white"/>
          </svg>
        </div>
        <div class="hero-text">
          <h1 class="hero-title">消息通知</h1>
          <p class="hero-sub">系统消息、预警提醒和操作通知</p>
        </div>
        <el-button class="btn-outline" :disabled="total === 0" @click="markAllRead">全部已读</el-button>
      </div>
    </div>

    <!-- 主体玻璃卡片 -->
    <div class="glass-card main-card" v-loading="loading">
      <!-- 统计条 -->
      <div class="stats-bar">
        <div class="stat-pill unread">
          <span class="stat-dot"></span>
          <span>{{ unread }} 条未读</span>
        </div>
        <div class="stat-pill">
          <span>共 {{ total }} 条消息</span>
        </div>
      </div>

      <!-- 通知列表 -->
      <div class="notif-list">
        <div v-if="list.length === 0 && !loading" class="empty-state">
          <div class="empty-animation">
            <svg viewBox="0 0 120 100" fill="none" class="empty-svg">
              <circle cx="60" cy="50" r="45" fill="rgba(99,102,241,0.05)" stroke="rgba(99,102,241,0.12)" stroke-width="1.5" stroke-dasharray="5 3"/>
              <path d="M60 20C60 20 42 32 42 50C42 59.941 50.059 68 60 68C69.941 68 78 59.941 78 50C78 32 60 20 60 20Z" fill="rgba(99,102,241,0.06)" stroke="rgba(99,102,241,0.2)" stroke-width="1.5"/>
              <path d="M52 50a8 8 0 0116 0" stroke="#6366f1" stroke-width="2" stroke-linecap="round"/>
              <circle cx="60" cy="38" r="3" fill="#6366f1"/>
            </svg>
          </div>
          <h3 class="empty-title">暂无消息</h3>
          <p class="empty-desc">您将在此收到系统通知和预警信息</p>
        </div>

        <div v-for="n in list" :key="n.id" class="notif-item" :class="{ unread: !n.is_read }" @click="handleClick(n)">
          <div class="ni-icon" :class="`icon-${n.notify_type}`">
            <svg viewBox="0 0 20 20" fill="currentColor" width="18" height="18">
              <path v-if="n.notify_type === 'warning'" d="M8.257 3.099c.765-1.36 2.722-1.36 3.486 0l5.58 9.92c.75 1.334-.213 2.98-1.742 2.98H4.42c-1.53 0-2.493-1.646-1.743-2.98l5.58-9.92zM11 13a1 1 0 11-2 0 1 1 0 012 0zm-1-8a1 1 0 00-1 1v3a1 1 0 002 0V6a1 1 0 00-1-1z"/>
              <path v-else d="M18 10a8 8 0 11-16 0 8 8 0 0116 0zm-7-4a1 1 0 11-2 0 1 1 0 012 0zm-1 9a1 1 0 100-2 1 1 0 000 2z"/>
            </svg>
          </div>
          <div class="ni-body">
            <div class="ni-header">
              <div class="ni-title-wrap">
                <span v-if="!n.is_read" class="unread-dot"></span>
                <span class="ni-title">{{ n.title }}</span>
              </div>
              <span class="ni-time">{{ fmtDate(n.create_time) }}</span>
            </div>
            <p v-if="n.content" class="ni-content">{{ n.content }}</p>
          </div>
          <button class="btn-del-notif" @click.stop="handleDelete(n.id)">
            <svg viewBox="0 0 16 16" fill="currentColor" width="14" height="14">
              <path d="M5.5 5.5A.5.5 0 016 6v6a.5.5 0 01-1 0V6a.5.5 0 01.5-.5zm2.5 0a.5.5 0 01.5.5v6a.5.5 0 01-1 0V6a.5.5 0 01.5-.5zm3 .5a.5.5 0 00-1 0v6a.5.5 0 001 0V6z"/>
              <path fill-rule="evenodd" d="M14.5 3a1 1 0 01-1 1H13v9a2 2 0 01-2 2H5a2 2 0 01-2-2V4h-.5a1 1 0 01-1-1V2a1 1 0 011-1H6a1 1 0 011-1h2a1 1 0 011 1h3.5a1 1 0 011 1v1zM4.118 4L4 4.059V13a1 1 0 001 1h6a1 1 0 001-1V4.059L11.882 4H4.118zM2.5 3V2h9v1h-9z"/>
            </svg>
          </button>
        </div>
      </div>

      <div v-if="total > 0" class="pagination-row">
        <span class="pagination-info">共 <strong>{{ total }}</strong> 条消息</span>
        <el-pagination v-model:current-page="page" v-model:page-size="page_size" :total="total" layout="prev, pager, next" @current-change="fetchList" />
      </div>
    </div>
  </div>
</template>

<script setup lang="ts">
import { ref, onMounted } from 'vue'
import { ElMessage } from 'element-plus'
import { notificationApi, type NotificationItem } from '@/api/notification'

const loading = ref(false)
const list = ref<NotificationItem[]>([])
const total = ref(0)
const unread = ref(0)
const page = ref(1)
const page_size = ref(20)

async function fetchList() {
  loading.value = true
  try {
    const res = await notificationApi.getList({ page: page.value, page_size: page_size.value })
    list.value = res.items
    total.value = res.total
    unread.value = res.unread
  } catch { ElMessage.error('获取通知失败') }
  finally { loading.value = false }
}

async function markAllRead() {
  try { await notificationApi.markAllRead(); ElMessage.success('全部已读'); fetchList() } catch { ElMessage.error('操作失败') }
}

async function handleDelete(id: number) {
  try { await notificationApi.delete(id); ElMessage.success('删除成功'); fetchList() } catch { ElMessage.error('删除失败') }
}

function handleClick(n: NotificationItem) {
  if (!n.is_read) fetchList()
}

function fmtDate(d: string) {
  return new Date(d).toLocaleString('zh-CN', { month: '2-digit', day: '2-digit', hour: '2-digit', minute: '2-digit' })
}

onMounted(() => { fetchList() })
</script>

<style scoped>
.notif-page { display: flex; flex-direction: column; gap: 20px; padding-bottom: 32px; }

/* ===== Hero ===== */
.hero-section { position: relative; border-radius: 20px; overflow: hidden; background: linear-gradient(135deg, #312e81 0%, #4338ca 50%, #6366f1 100%); }
.hero-bg { position: absolute; inset: 0; background: radial-gradient(ellipse at 80% 20%, rgba(255,255,255,0.08) 0%, transparent 60%), radial-gradient(ellipse at 20% 80%, rgba(99,102,241,0.3) 0%, transparent 50%); }
.hero-content { position: relative; z-index: 1; padding: 20px 24px; display: flex; align-items: center; gap: 16px; }
.hero-icon { flex-shrink: 0; width: 48px; height: 48px; }
.hero-icon svg { width: 100%; height: 100%; }
.hero-text { flex: 1; }
.hero-title { font-size: 20px; font-weight: 800; color: white; margin: 0 0 3px; }
.hero-sub { font-size: 13px; color: rgba(255,255,255,0.65); margin: 0; }
.btn-outline {
  height: 38px; border-radius: 10px;
  background: rgba(255,255,255,0.15) !important;
  border: 1px solid rgba(255,255,255,0.25) !important;
  color: white !important; font-weight: 600; font-size: 13px;
  backdrop-filter: blur(4px); transition: all 0.2s;
}
.btn-outline:hover:not(:disabled) { background: rgba(255,255,255,0.25) !important; }

/* ===== 玻璃卡片 ===== */
.glass-card { background: white; border-radius: 20px; border: 1px solid rgba(241,245,249,0.8); box-shadow: 0 1px 3px rgba(0,0,0,0.04), 0 4px 16px rgba(0,0,0,0.04); overflow: hidden; }
.main-card { padding: 0; position: relative; }

/* ===== 统计条 ===== */
.stats-bar {
  display: flex;
  align-items: center;
  gap: 12px;
  padding: 12px 20px;
  border-bottom: 1px solid #f1f5f9;
  background: #fafbfc;
}
.stat-pill {
  font-size: 12px;
  color: #64748b;
  display: flex;
  align-items: center;
  gap: 6px;
}
.stat-pill.unread { color: #ef4444; }
.stat-dot {
  width: 8px;
  height: 8px;
  border-radius: 50%;
  background: #ef4444;
}

/* ===== 通知列表 ===== */
.notif-list { padding: 0; }
.notif-item {
  display: flex;
  align-items: flex-start;
  gap: 14px;
  padding: 16px 20px;
  border-bottom: 1px solid #f8fafc;
  cursor: pointer;
  transition: background 0.2s;
}
.notif-item:hover { background: #fafbfc; }
.notif-item:last-child { border-bottom: none; }
.notif-item.unread { background: rgba(239,68,68,0.02); }
.notif-item.unread:hover { background: rgba(239,68,68,0.04); }

.ni-icon {
  width: 40px; height: 40px;
  border-radius: 12px;
  display: flex;
  align-items: center;
  justify-content: center;
  flex-shrink: 0;
  margin-top: 2px;
}
.icon-warning { background: rgba(245,158,11,0.1); color: #f59e0b; }
.icon-reminder { background: rgba(16,185,129,0.1); color: #10b981; }
.icon-system, .icon-default { background: rgba(99,102,241,0.1); color: #6366f1; }

.ni-body { flex: 1; min-width: 0; }
.ni-header { display: flex; align-items: center; justify-content: space-between; gap: 12px; margin-bottom: 4px; }
.ni-title-wrap { display: flex; align-items: center; gap: 8px; }
.unread-dot { width: 7px; height: 7px; border-radius: 50%; background: #ef4444; flex-shrink: 0; }
.ni-title { font-size: 14px; font-weight: 600; color: #1e293b; }
.ni-time { font-size: 12px; color: #94a3b8; flex-shrink: 0; }
.ni-content { font-size: 13px; color: #64748b; margin: 0; line-height: 1.6; display: -webkit-box; -webkit-line-clamp: 2; -webkit-box-orient: vertical; overflow: hidden; }

.btn-del-notif {
  width: 32px; height: 32px; border: none; border-radius: 8px;
  background: transparent; color: #94a3b8; cursor: pointer;
  display: flex; align-items: center; justify-content: center;
  flex-shrink: 0; transition: all 0.2s; margin-top: 4px;
}
.btn-del-notif:hover { background: rgba(239,68,68,0.08); color: #ef4444; }

/* ===== 空状态 ===== */
.empty-state { display: flex; flex-direction: column; align-items: center; text-align: center; padding: 80px 32px; }
.empty-animation { width: 120px; height: 100px; margin-bottom: 20px; }
.empty-svg { width: 100%; height: 100%; }
.empty-title { font-size: 18px; font-weight: 700; color: #0f172a; margin: 0 0 8px; }
.empty-desc { font-size: 14px; color: #94a3b8; margin: 0; }

/* ===== 分页 ===== */
.pagination-row {
  display: flex; align-items: center; justify-content: space-between;
  padding: 14px 20px; border-top: 1px solid #f1f5f9;
}
.pagination-info { font-size: 13px; color: #64748b; }
.pagination-info strong { color: #1e293b; font-weight: 700; }
</style>
