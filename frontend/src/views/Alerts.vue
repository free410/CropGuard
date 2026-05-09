<template>
  <div class="alerts-page">
    <!-- Hero 区域 -->
    <div class="hero-section">
      <div class="hero-bg"></div>
      <div class="hero-content">
        <div class="hero-icon">
          <svg viewBox="0 0 48 48" fill="none">
            <circle cx="24" cy="24" r="22" fill="rgba(255,255,255,0.15)" stroke="rgba(255,255,255,0.3)" stroke-width="1.5"/>
            <path d="M24 10C24 10 14 17 14 27C14 33.627 18.373 39 24 39C29.627 39 34 33.627 34 27C34 17 24 10 24 10Z" fill="rgba(255,255,255,0.2)" stroke="white" stroke-width="1.5"/>
            <path d="M24 20V28" stroke="white" stroke-width="2" stroke-linecap="round"/>
            <circle cx="24" cy="32" r="1.5" fill="white"/>
          </svg>
        </div>
        <div class="hero-text">
          <h1 class="hero-title">病虫害预警</h1>
          <p class="hero-sub">基于气象数据和历史识别记录，提前预警病虫害发生风险</p>
        </div>
        <el-button class="gen-btn" @click="generateAlerts">
          <svg viewBox="0 0 20 20" fill="currentColor" width="15" height="15">
            <path fill-rule="evenodd" d="M4 2a1 1 0 011 1v2.101a7.002 7.002 0 0111.601 2.566 1 1 0 11-1.885.666A5.002 5.002 0 005.999 7H9a1 1 0 010 2H4a1 1 0 01-1-1V3a1 1 0 011-1zm.008 9.057a1 1 0 011.276.61A5.002 5.002 0 0014.001 13H11a1 1 0 110-2h5a1 1 0 011 1v5a1 1 0 11-2 0v-2.101a7.002 7.002 0 01-11.601-2.566 1 1 0 01.61-1.276z" clip-rule="evenodd"/>
          </svg>
          生成预警报告
        </el-button>
      </div>
    </div>

    <!-- 主体玻璃卡片 -->
    <div class="glass-card main-card" v-loading="loading">
      <!-- 预警统计 -->
      <div class="stats-row">
        <div class="stat-tile" v-for="(s, i) in statTiles" :key="i" :class="`accent-${s.color}`">
          <div class="st-icon" :style="{ background: s.bg }">
            <el-icon :size="20" :color="s.color"><component :is="s.icon" /></el-icon>
          </div>
          <div class="st-info">
            <span class="st-val">{{ s.value }}</span>
            <span class="st-label">{{ s.label }}</span>
          </div>
        </div>
      </div>

      <!-- 预警列表 -->
      <div class="alerts-list">
        <div v-if="alerts.length === 0 && !loading" class="empty-state">
          <div class="empty-animation">
            <svg viewBox="0 0 120 100" fill="none" class="empty-svg">
              <circle cx="60" cy="50" r="45" fill="rgba(16,185,129,0.05)" stroke="rgba(16,185,129,0.12)" stroke-width="1.5" stroke-dasharray="5 3"/>
              <path d="M60 20C60 20 40 30 40 50C40 60.627 48.95 70 60 70C71.05 70 80 60.627 80 50C80 30 60 20 60 20Z" fill="rgba(16,185,129,0.08)" stroke="rgba(16,185,129,0.2)" stroke-width="1.5"/>
              <path d="M60 35v15" stroke="#10b981" stroke-width="2" stroke-linecap="round"/>
              <circle cx="60" cy="55" r="2.5" fill="#10b981"/>
            </svg>
          </div>
          <h3 class="empty-title">暂无预警信息</h3>
          <p class="empty-desc">系统将根据气象和历史数据自动生成病虫害预警</p>
          <el-button class="btn-goto" @click="generateAlerts">立即生成预警报告</el-button>
        </div>

        <div v-else class="alert-cards">
          <div
            v-for="(alert, i) in alerts"
            :key="alert.id"
            class="alert-card"
            :class="[`risk-${riskClass(alert.risk_level)}`, { 'is-read': alert.is_read }]"
            :style="{ animationDelay: `${i * 60}ms` }"
          >
            <div class="ac-risk-col">
              <div class="risk-indicator">
                <div class="ri-dot" :class="`ri-${riskClass(alert.risk_level)}`"></div>
                <span class="ri-label" :class="`ri-text-${riskClass(alert.risk_level)}`">{{ alert.risk_level }}</span>
              </div>
            </div>
            <div class="ac-body">
              <div class="ac-header">
                <span class="ac-crop">{{ alert.crop_name }}</span>
                <span class="ac-disease">{{ alert.disease_name }}</span>
                <span class="ac-time">{{ fmtDate(alert.create_time) }}</span>
              </div>
              <p class="ac-desc">{{ alert.description }}</p>
            </div>
            <div class="ac-actions">
              <el-button v-if="!alert.is_read" class="btn-read" @click="markRead(alert.id)">
                <svg viewBox="0 0 16 16" fill="currentColor" width="13" height="13">
                  <path d="M8 1.5a6.5 6.5 0 100 13 6.5 6.5 0 000-13zM6.854 6.146a.5.5 0 010 .708l-2.5 2.5a.5.5 0 01-.708-.708L5.793 6.5 4.146 4.854a.5.5 0 01.708-.708l2.5 2.5a.5.5 0 01-.5.5H6.5a.5.5 0 01-.5-.5H6.854zM11.5 5.5a.5.5 0 01-.5.5H6.854a.5.5 0 010-.708l2.5-2.5a.5.5 0 01.708.708L7.793 6.5l1.646 1.646a.5.5 0 01-.708.708l-2.5-2.5a.5.5 0 01.5-.5h4.146a.5.5 0 01.5.5z"/>
                </svg>
                标记已读
              </el-button>
              <el-button class="btn-del" @click="handleDelete(alert.id)">
                <svg viewBox="0 0 16 16" fill="currentColor" width="13" height="13">
                  <path d="M5.5 5.5A.5.5 0 016 6v6a.5.5 0 01-1 0V6a.5.5 0 01.5-.5zm2.5 0a.5.5 0 01.5.5v6a.5.5 0 01-1 0V6a.5.5 0 01.5-.5zm3 .5a.5.5 0 00-1 0v6a.5.5 0 001 0V6z"/>
                  <path fill-rule="evenodd" d="M14.5 3a1 1 0 01-1 1H13v9a2 2 0 01-2 2H5a2 2 0 01-2-2V4h-.5a1 1 0 01-1-1V2a1 1 0 011-1H6a1 1 0 011-1h2a1 1 0 011 1h3.5a1 1 0 011 1v1zM4.118 4L4 4.059V13a1 1 0 001 1h6a1 1 0 001-1V4.059L11.882 4H4.118zM2.5 3V2h9v1h-9z"/>
                </svg>
                删除
              </el-button>
            </div>
          </div>
        </div>
      </div>

      <div v-if="pagination.total > 0" class="pagination-row">
        <span class="pagination-info">共 <strong>{{ pagination.total }}</strong> 条预警信息</span>
        <el-pagination
          v-model:current-page="pagination.page"
          v-model:page-size="pagination.page_size"
          :total="pagination.total"
          :page-sizes="[10, 20, 50]"
          layout="sizes, prev, pager, next"
          @size-change="handleSizeChange"
          @current-change="handlePageChange"
        />
      </div>
    </div>
  </div>
</template>

<script setup lang="ts">
import { ref, computed, onMounted } from 'vue'
import { ElMessage } from 'element-plus'
import { alertApi, type AlertItem } from '@/api/alert'
import { Refresh, Bell, Warning, BellFilled, CircleCheckFilled } from '@element-plus/icons-vue'

const loading = ref(false)
const alerts = ref<AlertItem[]>([])
const pagination = ref({ page: 1, page_size: 20, total: 0 })

const statTiles = computed(() => [
  { label: '高风险预警', value: alerts.value.filter(a => a.risk_level === '高风险' && !a.is_read).length, color: '#ef4444', bg: 'rgba(239,68,68,0.1)', icon: Warning },
  { label: '中风险预警', value: alerts.value.filter(a => a.risk_level === '中风险' && !a.is_read).length, color: '#f59e0b', bg: 'rgba(245,158,11,0.1)', icon: Bell },
  { label: '低风险预警', value: alerts.value.filter(a => a.risk_level === '低风险' && !a.is_read).length, color: '#10b981', bg: 'rgba(16,185,129,0.1)', icon: CircleCheckFilled },
  { label: '未读总数', value: alerts.value.filter(a => !a.is_read).length, color: '#6366f1', bg: 'rgba(99,102,241,0.1)', icon: BellFilled },
])

async function fetchAlerts() {
  loading.value = true
  try {
    const res = await alertApi.getList(pagination.value.page, pagination.value.page_size)
    alerts.value = res.items
    pagination.value.total = res.total
  } catch { ElMessage.error('获取预警列表失败') }
  finally { loading.value = false }
}

async function generateAlerts() {
  try {
    const res = await alertApi.generate()
    ElMessage.success(res.message)
    pagination.value.page = 1
    fetchAlerts()
  } catch { ElMessage.error('生成失败') }
}

async function markRead(id: number) {
  try { await alertApi.markRead(id); fetchAlerts() } catch { ElMessage.error('操作失败') }
}

async function handleDelete(id: number) {
  try { await alertApi.delete(id); ElMessage.success('删除成功'); fetchAlerts() } catch { ElMessage.error('删除失败') }
}

function handleSizeChange() {
  pagination.value.page = 1
  fetchAlerts()
}

function handlePageChange() {
  fetchAlerts()
}

function fmtDate(d: string) {
  return new Date(d).toLocaleString('zh-CN', { month: '2-digit', day: '2-digit', hour: '2-digit', minute: '2-digit' })
}

function riskClass(level: string) {
  if (level === '高风险') return 'high'
  if (level === '中风险') return 'middle'
  return 'low'
}

onMounted(() => { fetchAlerts() })
</script>

<style scoped>
.alerts-page { display: flex; flex-direction: column; gap: 20px; padding-bottom: 32px; }

/* ===== Hero ===== */
.hero-section {
  position: relative;
  border-radius: 20px;
  overflow: hidden;
  background: linear-gradient(135deg, #9f1239 0%, #be123c 40%, #e11d48 100%);
}
.hero-bg {
  position: absolute;
  inset: 0;
  background:
    radial-gradient(ellipse at 80% 20%, rgba(255,255,255,0.08) 0%, transparent 60%),
    radial-gradient(ellipse at 20% 80%, rgba(239,68,68,0.3) 0%, transparent 50%);
}
.hero-content {
  position: relative;
  z-index: 1;
  padding: 20px 24px;
  display: flex;
  align-items: center;
  gap: 16px;
}
.hero-icon { flex-shrink: 0; width: 48px; height: 48px; }
.hero-icon svg { width: 100%; height: 100%; }
.hero-text { flex: 1; }
.hero-title { font-size: 20px; font-weight: 800; color: white; margin: 0 0 3px; }
.hero-sub { font-size: 13px; color: rgba(255,255,255,0.65); margin: 0; }
.gen-btn {
  height: 38px;
  border-radius: 10px;
  background: rgba(255,255,255,0.15) !important;
  border: 1px solid rgba(255,255,255,0.25) !important;
  color: white !important;
  font-weight: 600;
  font-size: 13px;
  display: flex;
  align-items: center;
  gap: 6px;
  backdrop-filter: blur(4px);
  transition: all 0.2s;
}
.gen-btn:hover { background: rgba(255,255,255,0.25) !important; transform: translateY(-1px); }

/* ===== 玻璃卡片 ===== */
.glass-card {
  background: white;
  border-radius: 20px;
  border: 1px solid rgba(241,245,249,0.8);
  box-shadow: 0 1px 3px rgba(0,0,0,0.04), 0 4px 16px rgba(0,0,0,0.04);
  overflow: hidden;
}
.main-card { padding: 0; position: relative; }

/* ===== 统计行 ===== */
.stats-row {
  display: grid;
  grid-template-columns: repeat(4, 1fr);
  gap: 0;
  border-bottom: 1px solid #f1f5f9;
}
.stat-tile {
  display: flex;
  align-items: center;
  gap: 12px;
  padding: 16px 20px;
  border-right: 1px solid #f1f5f9;
  transition: background 0.2s;
}
.stat-tile:last-child { border-right: none; }
.stat-tile:hover { background: #fafbfc; }
.st-icon {
  width: 40px;
  height: 40px;
  border-radius: 12px;
  display: flex;
  align-items: center;
  justify-content: center;
  flex-shrink: 0;
}
.st-val { display: block; font-size: 24px; font-weight: 800; color: #0f172a; line-height: 1; }
.st-label { display: block; font-size: 12px; color: #94a3b8; margin-top: 3px; }

/* ===== 预警列表 ===== */
.alerts-list { padding: 16px 20px; }
.alert-cards { display: flex; flex-direction: column; gap: 10px; }
.alert-card {
  display: flex;
  align-items: flex-start;
  gap: 16px;
  padding: 16px;
  border-radius: 14px;
  border: 1px solid #f1f5f9;
  transition: all 0.2s;
  opacity: 0;
  animation: cardIn 0.4s ease-out forwards;
}
@keyframes cardIn { from { opacity: 0; transform: translateY(8px); } to { opacity: 1; transform: translateY(0); } }
.alert-card:hover { box-shadow: 0 4px 16px rgba(0,0,0,0.06); transform: translateX(2px); }
.alert-card.is-read { opacity: 0.55; }
.alert-card.risk-high { border-left: 3px solid #ef4444; background: rgba(239,68,68,0.02); }
.alert-card.risk-middle { border-left: 3px solid #f59e0b; background: rgba(245,158,11,0.02); }
.alert-card.risk-low { border-left: 3px solid #10b981; background: rgba(16,185,129,0.02); }

.ac-risk-col { flex-shrink: 0; padding-top: 2px; }
.risk-indicator { display: flex; flex-direction: column; align-items: center; gap: 5px; min-width: 60px; }
.ri-dot { width: 10px; height: 10px; border-radius: 50%; }
.ri-high { background: #ef4444; box-shadow: 0 0 8px rgba(239,68,68,0.4); }
.ri-middle { background: #f59e0b; }
.ri-low { background: #10b981; }
.ri-label { font-size: 11px; font-weight: 700; }
.ri-text-high { color: #dc2626; }
.ri-text-middle { color: #d97706; }
.ri-text-low { color: #059669; }

.ac-body { flex: 1; min-width: 0; }
.ac-header { display: flex; align-items: center; gap: 10px; margin-bottom: 6px; flex-wrap: wrap; }
.ac-crop { font-size: 12px; font-weight: 600; background: rgba(16,185,129,0.1); color: #10b981; padding: 2px 10px; border-radius: 20px; }
.ac-disease { font-size: 14px; font-weight: 700; color: #1e293b; }
.ac-time { font-size: 12px; color: #94a3b8; margin-left: auto; }
.ac-desc { font-size: 13px; color: #64748b; margin: 0; line-height: 1.6; }

.ac-actions { display: flex; flex-direction: column; gap: 6px; flex-shrink: 0; }
.btn-read, .btn-del {
  display: flex;
  align-items: center;
  gap: 5px;
  font-size: 12px;
  font-weight: 600;
  padding: 5px 12px;
  border-radius: 8px;
  border: 1px solid #e2e8f0;
  background: transparent;
  color: #64748b;
  transition: all 0.2s;
  white-space: nowrap;
}
.btn-read:hover { border-color: #10b981; color: #10b981; background: rgba(16,185,129,0.05); }
.btn-del:hover { border-color: #ef4444; color: #ef4444; background: rgba(239,68,68,0.05); }

/* ===== 空状态 ===== */
.empty-state {
  display: flex;
  flex-direction: column;
  align-items: center;
  text-align: center;
  padding: 60px 32px;
}
.empty-animation { width: 120px; height: 100px; margin-bottom: 20px; }
.empty-svg { width: 100%; height: 100%; }
.empty-title { font-size: 18px; font-weight: 700; color: #0f172a; margin: 0 0 8px; }
.empty-desc { font-size: 14px; color: #94a3b8; margin: 0 0 24px; line-height: 1.6; max-width: 280px; }
.btn-goto {
  background: linear-gradient(135deg, #10b981, #059669) !important;
  border: none !important;
  color: white !important;
  border-radius: 10px;
  font-weight: 600;
  font-size: 13px;
  padding: 10px 24px;
  display: flex;
  align-items: center;
  gap: 6px;
  box-shadow: 0 4px 14px rgba(16,185,129,0.3);
  transition: all 0.2s;
}
.btn-goto:hover { transform: translateY(-1px); box-shadow: 0 6px 20px rgba(16,185,129,0.4); }

/* ===== 分页 ===== */
.pagination-row { display: flex; align-items: center; justify-content: space-between; padding: 16px 20px; border-top: 1px solid #f1f5f9; }
.pagination-info { font-size: 13px; color: #64748b; }
.pagination-info strong { color: #1e293b; font-weight: 700; }
</style>
