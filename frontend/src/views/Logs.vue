<template>
  <div class="logs-page">
    <!-- Hero 区域 -->
    <div class="hero-section">
      <div class="hero-bg"></div>
      <div class="hero-content">
        <div class="hero-icon">
          <svg viewBox="0 0 48 48" fill="none">
            <circle cx="24" cy="24" r="22" fill="rgba(255,255,255,0.15)" stroke="rgba(255,255,255,0.3)" stroke-width="1.5"/>
            <rect x="12" y="12" width="24" height="24" rx="4" fill="rgba(255,255,255,0.15)" stroke="white" stroke-width="1.5"/>
            <path d="M18 20h12M18 26h8M18 32h6" stroke="white" stroke-width="1.5" stroke-linecap="round"/>
          </svg>
        </div>
        <div class="hero-text">
          <h1 class="hero-title">操作日志</h1>
          <p class="hero-sub">系统操作记录与审计追踪（仅管理员可见）</p>
        </div>
      </div>
    </div>

    <!-- 主体玻璃卡片 -->
    <div class="glass-card main-card" v-loading="loading">
      <div v-if="logs.length === 0 && !loading" class="empty-state">
        <div class="empty-animation">
          <svg viewBox="0 0 120 100" fill="none" class="empty-svg">
            <circle cx="60" cy="50" r="45" fill="rgba(99,102,241,0.05)" stroke="rgba(99,102,241,0.12)" stroke-width="1.5" stroke-dasharray="5 3"/>
            <rect x="36" y="28" width="48" height="44" rx="8" fill="rgba(99,102,241,0.06)" stroke="rgba(99,102,241,0.2)" stroke-width="1.5" stroke-dasharray="4 3"/>
            <path d="M44 42h32M44 52h20M44 62h14" stroke="#6366f1" stroke-width="1.5" stroke-linecap="round"/>
          </svg>
        </div>
        <h3 class="empty-title">暂无操作记录</h3>
        <p class="empty-desc">系统将在用户操作时自动记录日志</p>
      </div>

      <div v-else class="table-section">
        <div class="table-wrap">
          <table class="log-table">
            <thead>
              <tr>
                <th class="col-id">ID</th>
                <th class="col-action">操作类型</th>
                <th class="col-obj">操作对象</th>
                <th class="col-desc">描述</th>
                <th class="col-ip">IP地址</th>
                <th class="col-time">时间</th>
              </tr>
            </thead>
            <tbody>
              <tr v-for="row in logs" :key="row.id" class="log-row">
                <td class="col-id"><span class="id-tag">{{ row.id }}</span></td>
                <td class="col-action">
                  <span class="action-tag">{{ row.action }}</span>
                </td>
                <td class="col-obj">
                  <span class="obj-tag">{{ row.target_type || '—' }}</span>
                </td>
                <td class="col-desc">
                  <span class="desc-text">{{ row.description || '—' }}</span>
                </td>
                <td class="col-ip">
                  <span class="ip-v">{{ row.ip_address || '—' }}</span>
                </td>
                <td class="col-time">
                  <span class="time-v">{{ fmtDate(row.create_time) }}</span>
                </td>
              </tr>
            </tbody>
          </table>
        </div>

        <div v-if="total > 0" class="pagination-row">
          <span class="pagination-info">共 <strong>{{ total }}</strong> 条记录</span>
          <el-pagination
            v-model:current-page="page"
            v-model:page-size="page_size"
            :total="total"
            layout="sizes, prev, pager, next"
            @size-change="fetchLogs"
            @current-change="fetchLogs"
          />
        </div>
      </div>
    </div>
  </div>
</template>

<script setup lang="ts">
import { ref, onMounted } from 'vue'
import { ElMessage } from 'element-plus'
import { logApi, type LogItem } from '@/api/log'

const loading = ref(false)
const logs = ref<LogItem[]>([])
const page = ref(1)
const page_size = ref(20)
const total = ref(0)

async function fetchLogs() {
  loading.value = true
  try { const res = await logApi.getList({ page: page.value, page_size: page_size.value }); logs.value = res.items; total.value = res.total } catch { ElMessage.error('获取日志失败') }
  finally { loading.value = false }
}

function fmtDate(d: string) { return new Date(d).toLocaleString('zh-CN') }

onMounted(() => { fetchLogs() })
</script>

<style scoped>
.logs-page { display: flex; flex-direction: column; gap: 20px; padding-bottom: 32px; }

/* ===== Hero ===== */
.hero-section { position: relative; border-radius: 20px; overflow: hidden; background: linear-gradient(135deg, #1e3a5f 0%, #1e40af 50%, #3b82f6 100%); }
.hero-bg { position: absolute; inset: 0; background: radial-gradient(ellipse at 80% 20%, rgba(255,255,255,0.08) 0%, transparent 60%), radial-gradient(ellipse at 20% 80%, rgba(59,130,246,0.3) 0%, transparent 50%); }
.hero-content { position: relative; z-index: 1; padding: 20px 24px; display: flex; align-items: center; gap: 16px; }
.hero-icon { flex-shrink: 0; width: 48px; height: 48px; }
.hero-icon svg { width: 100%; height: 100%; }
.hero-text { flex: 1; }
.hero-title { font-size: 20px; font-weight: 800; color: white; margin: 0 0 3px; }
.hero-sub { font-size: 13px; color: rgba(255,255,255,0.65); margin: 0; }

/* ===== 玻璃卡片 ===== */
.glass-card { background: white; border-radius: 20px; border: 1px solid rgba(241,245,249,0.8); box-shadow: 0 1px 3px rgba(0,0,0,0.04), 0 4px 16px rgba(0,0,0,0.04); overflow: hidden; }
.main-card { padding: 0; position: relative; }

/* ===== 表格 ===== */
.table-section { padding: 0; }
.table-wrap { overflow-x: auto; }
.log-table { width: 100%; border-collapse: collapse; font-size: 14px; }
.log-table thead tr { background: #f8fafc; }
.log-table th {
  padding: 12px 16px; text-align: left;
  font-size: 12px; font-weight: 700; color: #64748b;
  text-transform: uppercase; letter-spacing: 0.5px;
  border-bottom: 1px solid #f1f5f9; white-space: nowrap;
}
.log-row { border-bottom: 1px solid #f8fafc; transition: background 0.15s; }
.log-row:hover { background: #fafbfc; }
.log-row:last-child { border-bottom: none; }
.log-table td { padding: 14px 16px; vertical-align: middle; }

.col-id { width: 60px; }
.col-action { width: 140px; }
.col-obj { width: 140px; }
.col-ip { width: 130px; }
.col-time { width: 160px; }
.col-desc { }

.id-tag { font-size: 11px; font-weight: 700; color: #94a3b8; }
.action-tag { font-size: 12px; font-weight: 600; background: rgba(99,102,241,0.1); color: #6366f1; padding: 4px 12px; border-radius: 20px; }
.obj-tag { font-size: 12px; font-weight: 600; background: rgba(16,185,129,0.1); color: #10b981; padding: 4px 12px; border-radius: 20px; }
.desc-text { font-size: 13px; color: #64748b; max-width: 200px; display: -webkit-box; -webkit-line-clamp: 2; -webkit-box-orient: vertical; overflow: hidden; }
.ip-v { font-size: 12px; color: #64748b; font-family: 'JetBrains Mono', monospace; }
.time-v { font-size: 12px; color: #94a3b8; }

/* ===== 空状态 ===== */
.empty-state { display: flex; flex-direction: column; align-items: center; text-align: center; padding: 80px 32px; }
.empty-animation { width: 120px; height: 100px; margin-bottom: 20px; }
.empty-svg { width: 100%; height: 100%; }
.empty-title { font-size: 18px; font-weight: 700; color: #0f172a; margin: 0 0 8px; }
.empty-desc { font-size: 14px; color: #94a3b8; margin: 0; }

/* ===== 分页 ===== */
.pagination-row { display: flex; align-items: center; justify-content: space-between; padding: 16px 20px; border-top: 1px solid #f1f5f9; }
.pagination-info { font-size: 13px; color: #64748b; }
.pagination-info strong { color: #1e293b; font-weight: 700; }
</style>
