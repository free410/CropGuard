<template>
  <div class="calendar-page">
    <!-- Hero 区域 -->
    <div class="hero-section">
      <div class="hero-bg"></div>
      <div class="hero-content">
        <div class="hero-icon">
          <svg viewBox="0 0 48 48" fill="none">
            <circle cx="24" cy="24" r="22" fill="rgba(255,255,255,0.15)" stroke="rgba(255,255,255,0.3)" stroke-width="1.5"/>
            <rect x="10" y="14" width="28" height="24" rx="4" fill="rgba(255,255,255,0.15)" stroke="white" stroke-width="1.5"/>
            <path d="M10 22h28" stroke="white" stroke-width="1.5"/>
            <path d="M16 10v4M32 10v4" stroke="white" stroke-width="1.5" stroke-linecap="round"/>
          </svg>
        </div>
        <div class="hero-text">
          <h1 class="hero-title">农事日历</h1>
          <p class="hero-sub">安排和记录全年农事活动，合理规划生产管理</p>
        </div>
        <div class="hero-actions">
          <el-button class="btn-outline" @click="generateEvents">导入预设日程</el-button>
          <el-button class="add-btn" @click="showForm = true">
            <svg viewBox="0 0 20 20" fill="currentColor" width="15" height="15">
              <path fill-rule="evenodd" d="M10 3a1 1 0 011 1v5h5a1 1 0 110 2h-5v5a1 1 0 11-2 0v-5H4a1 1 0 110-2h5V4a1 1 0 011-1z" clip-rule="evenodd"/>
            </svg>
            添加日程
          </el-button>
        </div>
      </div>
    </div>

    <!-- 主体玻璃卡片 -->
    <div class="glass-card main-card">
      <!-- 月份选择 + 类型筛选 -->
      <div class="filter-bar">
        <el-date-picker v-model="currentMonth" type="month" placeholder="选择月份" style="width:160px" />
        <div class="event-types">
          <button
            v-for="t in eventTypes" :key="t.key"
            class="type-chip" :class="[`type-${t.key}`, { active: filterType === t.key }]"
            @click="filterType = filterType === t.key ? '' : t.key"
          >{{ t.label }}</button>
        </div>
      </div>

      <!-- 日历主体 -->
      <div class="cal-header">
        <div v-for="d in ['周日','周一','周二','周三','周四','周五','周六']" :key="d" class="cal-th">{{ d }}</div>
      </div>
      <div class="cal-grid">
        <div v-for="(cell, i) in calendarCells" :key="i" class="cal-cell" :class="{ 'is-today': cell.isToday, 'is-empty': !cell.day }">
          <div v-if="cell.day" class="cell-inner">
            <div class="cell-date" :class="{ today: cell.isToday }">{{ cell.day }}</div>
            <div class="cell-events">
              <div
                v-for="ev in cell.events.slice(0, 2)"
                :key="ev.id"
                class="event-dot" :class="[`event-type-${ev.event_type}`, { 'is-done': ev.is_done }]"
                @click="showDetail(ev)"
              >
                <svg v-if="ev.is_done" viewBox="0 0 10 10" fill="currentColor" width="9" height="9">
                  <path d="M8.5 2.5l-5 5L1 5" stroke="currentColor" stroke-width="1.5" fill="none" stroke-linecap="round"/>
                </svg>
                {{ ev.title }}
              </div>
              <div v-if="cell.events.length > 2" class="more-events" @click="showDetail(cell.events[0])">+{{ cell.events.length - 2 }} 更多</div>
            </div>
          </div>
        </div>
      </div>
    </div>

    <!-- 事件详情弹窗 -->
    <el-dialog v-model="detailVisible" title="" width="500px" class="detail-dialog">
      <template #header>
        <div class="dialog-header" v-if="currentEvent">
          <div class="dialog-header-icon" :class="`icon-${currentEvent.event_type}`">
            <svg viewBox="0 0 24 24" fill="none">
              <circle cx="12" cy="12" r="10" stroke="currentColor" stroke-width="1.5"/>
              <path d="M12 7v5m0 3h.01" stroke="currentColor" stroke-width="2" stroke-linecap="round"/>
            </svg>
          </div>
          <div>
            <p class="dialog-title">{{ currentEvent.title }}</p>
            <p class="dialog-subtitle">{{ fmtDate(currentEvent.event_date) }}</p>
          </div>
        </div>
      </template>
      <div v-if="currentEvent" class="event-detail">
        <div class="ed-row"><span class="ed-k">作物</span><span class="ed-v">{{ currentEvent.crop_name || '—' }}</span></div>
        <div class="ed-row">
          <span class="ed-k">类型</span>
          <span class="type-pill-lg" :class="`type-${currentEvent.event_type}`">{{ currentEvent.event_type || '—' }}</span>
        </div>
        <div class="ed-row">
          <span class="ed-k">状态</span>
          <span class="ed-v" :style="{ color: currentEvent.is_done ? '#10b981' : '#f59e0b' }">{{ currentEvent.is_done ? '已完成' : '未完成' }}</span>
        </div>
        <div v-if="currentEvent.content" class="ed-row"><span class="ed-k">详情</span><p class="ed-desc">{{ currentEvent.content }}</p></div>
      </div>
      <template #footer>
        <el-button @click="toggleDone(currentEvent!)">{{ currentEvent?.is_done ? '标记未完成' : '标记完成' }}</el-button>
        <el-button class="btn-del" @click="handleDelete">删除</el-button>
        <el-button @click="detailVisible = false">关闭</el-button>
      </template>
    </el-dialog>

    <!-- 添加弹窗 -->
    <el-dialog v-model="showForm" title="" width="500px" class="add-dialog">
      <template #header>
        <div class="dialog-header">
          <div class="dialog-header-icon green">
            <svg viewBox="0 0 24 24" fill="none">
              <circle cx="12" cy="12" r="10" stroke="#10b981" stroke-width="1.5"/>
              <path d="M12 7v5m0 3h.01" stroke="#10b981" stroke-width="2" stroke-linecap="round"/>
            </svg>
          </div>
          <div>
            <p class="dialog-title">添加农事日程</p>
            <p class="dialog-subtitle">记录您的农事活动安排</p>
          </div>
        </div>
      </template>
      <el-form :model="form" label-position="top" class="add-form">
        <el-form-item label="日程标题" required><el-input v-model="form.title" placeholder="如：番茄晚疫病防治" /></el-form-item>
        <el-form-item label="作物名称"><el-input v-model="form.crop_name" placeholder="如：番茄" /></el-form-item>
        <el-form-item label="事件类型"><el-select v-model="form.event_type" style="width:100%"><el-option v-for="t in eventTypes" :key="t.key" :label="t.label" :value="t.key" /></el-select></el-form-item>
        <el-form-item label="日程日期" required><el-date-picker v-model="form.event_date" type="date" value-format="YYYY-MM-DDTHH:mm:ss" style="width:100%" /></el-form-item>
        <el-form-item label="详细说明"><el-input v-model="form.content" type="textarea" :rows="3" placeholder="详细描述此次农事活动" /></el-form-item>
      </el-form>
      <template #footer>
        <el-button @click="showForm = false">取消</el-button>
        <el-button type="primary" class="btn-submit" @click="handleCreate">确定添加</el-button>
      </template>
    </el-dialog>
  </div>
</template>

<script setup lang="ts">
import { ref, reactive, computed, onMounted } from 'vue'
import { ElMessage } from 'element-plus'
import { calendarApi, type CalendarEvent } from '@/api/calendar'

const allEvents = ref<CalendarEvent[]>([])
const currentMonth = ref(new Date())
const filterType = ref('')
const showForm = ref(false)
const detailVisible = ref(false)
const currentEvent = ref<CalendarEvent | null>(null)
const form = reactive({ title: '', crop_name: '', event_type: '', event_date: '', content: '' })

const eventTypes = [
  { key: '播种', label: '播种' },
  { key: '施肥', label: '施肥' },
  { key: '灌溉', label: '灌溉' },
  { key: '防治', label: '防治' },
  { key: '收获', label: '收获' },
  { key: '管理', label: '管理' },
]

async function fetchEvents() {
  const year = currentMonth.value.getFullYear()
  const month = currentMonth.value.getMonth() + 1
  try {
    const res = await calendarApi.getList({ year, month })
    allEvents.value = res.items
  } catch { ElMessage.error('获取日历失败') }
}

const calendarCells = computed(() => {
  const year = currentMonth.value.getFullYear()
  const month = currentMonth.value.getMonth()
  const firstDay = new Date(year, month, 1).getDay()
  const daysInMonth = new Date(year, month + 1, 0).getDate()
  const today = new Date()
  const events = filterType.value ? allEvents.value.filter(e => e.event_type === filterType.value) : allEvents.value
  const cells = []
  for (let i = 0; i < firstDay; i++) cells.push({ day: 0, events: [], isToday: false })
  for (let d = 1; d <= daysInMonth; d++) {
    const dateStr = `${year}-${String(month + 1).padStart(2, '0')}-${String(d).padStart(2, '0')}`
    const dayEvents = events.filter(e => e.event_date?.startsWith(dateStr))
    const isToday = today.getFullYear() === year && today.getMonth() === month && today.getDate() === d
    cells.push({ day: d, events: dayEvents, isToday })
  }
  return cells
})

function showDetail(ev: CalendarEvent) { currentEvent.value = ev; detailVisible.value = true }

async function toggleDone(ev: CalendarEvent) {
  try { await calendarApi.toggleDone(ev.id); detailVisible.value = false; fetchEvents(); ElMessage.success('状态已更新') } catch { ElMessage.error('操作失败') }
}

async function handleDelete() {
  if (!currentEvent.value) return
  try { await calendarApi.delete(currentEvent.value.id); detailVisible.value = false; fetchEvents(); ElMessage.success('删除成功') } catch { ElMessage.error('删除失败') }
}

async function handleCreate() {
  if (!form.title || !form.event_date) { ElMessage.warning('请填写标题和日期'); return }
  try { await calendarApi.create(form as any); ElMessage.success('添加成功'); showForm.value = false; Object.assign(form, { title: '', crop_name: '', event_type: '', event_date: '', content: '' }); fetchEvents() } catch { ElMessage.error('添加失败') }
}

async function generateEvents() {
  try { const res = await calendarApi.generate(); ElMessage.success(res.message); fetchEvents() } catch { ElMessage.error('生成失败') }
}

function fmtDate(d: string) { return new Date(d).toLocaleDateString('zh-CN', { year: 'numeric', month: 'long', day: 'numeric' }) }

onMounted(() => { fetchEvents() })
</script>

<style scoped>
.calendar-page { display: flex; flex-direction: column; gap: 20px; padding-bottom: 32px; }

/* ===== Hero ===== */
.hero-section { position: relative; border-radius: 20px; overflow: hidden; background: linear-gradient(135deg, #064e3b 0%, #047857 50%, #059669 100%); }
.hero-bg { position: absolute; inset: 0; background: radial-gradient(ellipse at 80% 20%, rgba(255,255,255,0.08) 0%, transparent 60%), radial-gradient(ellipse at 20% 80%, rgba(16,185,129,0.3) 0%, transparent 50%); }
.hero-content { position: relative; z-index: 1; padding: 20px 24px; display: flex; align-items: center; gap: 16px; }
.hero-icon { flex-shrink: 0; width: 48px; height: 48px; }
.hero-icon svg { width: 100%; height: 100%; }
.hero-text { flex: 1; }
.hero-title { font-size: 20px; font-weight: 800; color: white; margin: 0 0 3px; }
.hero-sub { font-size: 13px; color: rgba(255,255,255,0.65); margin: 0; }
.hero-actions { display: flex; gap: 10px; }
.add-btn, .btn-outline {
  height: 38px; border-radius: 10px; font-weight: 600; font-size: 13px;
  display: flex; align-items: center; gap: 6px;
}
.add-btn { background: rgba(255,255,255,0.15) !important; border: 1px solid rgba(255,255,255,0.25) !important; color: white !important; backdrop-filter: blur(4px); transition: all 0.2s; }
.add-btn:hover { background: rgba(255,255,255,0.25) !important; }
.btn-outline { background: transparent !important; border: 1px solid rgba(255,255,255,0.25) !important; color: rgba(255,255,255,0.8) !important; transition: all 0.2s; }
.btn-outline:hover { background: rgba(255,255,255,0.1) !important; }

/* ===== 玻璃卡片 ===== */
.glass-card { background: white; border-radius: 20px; border: 1px solid rgba(241,245,249,0.8); box-shadow: 0 1px 3px rgba(0,0,0,0.04), 0 4px 16px rgba(0,0,0,0.04); overflow: hidden; }
.main-card { padding: 0; }

/* ===== 筛选栏 ===== */
.filter-bar { display: flex; align-items: center; gap: 16px; padding: 14px 20px; border-bottom: 1px solid #f1f5f9; flex-wrap: wrap; background: #fafbfc; }
.event-types { display: flex; gap: 8px; flex-wrap: wrap; }
.type-chip {
  font-size: 12px; font-weight: 600; padding: 4px 14px; border-radius: 20px;
  cursor: pointer; transition: all 0.2s; border: 1px solid transparent;
}
.type-chip:hover { opacity: 0.8; }
.type-chip.type-播种 { background: rgba(16,185,129,0.1); color: #10b981; }
.type-chip.type-施肥 { background: rgba(99,102,241,0.1); color: #6366f1; }
.type-chip.type-灌溉 { background: rgba(14,165,233,0.1); color: #0ea5e9; }
.type-chip.type-防治 { background: rgba(239,68,68,0.1); color: #ef4444; }
.type-chip.type-收获 { background: rgba(245,158,11,0.1); color: #f59e0b; }
.type-chip.type-管理 { background: rgba(139,92,246,0.1); color: #8b5cf6; }
.type-chip.active { border-color: currentColor; box-shadow: 0 0 0 2px currentColor; }

/* ===== 日历 ===== */
.cal-header { display: grid; grid-template-columns: repeat(7, 1fr); background: #f8fafc; border-bottom: 1px solid #f1f5f9; }
.cal-th { padding: 12px; text-align: center; font-size: 12px; font-weight: 700; color: #94a3b8; }
.cal-grid { display: grid; grid-template-columns: repeat(7, 1fr); }
.cal-cell { min-height: 100px; border-right: 1px solid #f1f5f9; border-bottom: 1px solid #f1f5f9; }
.cal-cell:nth-child(7n) { border-right: none; }
.cal-cell.is-empty { background: #fafafa; }
.cell-inner { padding: 8px; height: 100%; }
.cell-date {
  font-size: 13px; font-weight: 600; color: #334155;
  margin-bottom: 4px; display: inline-flex; align-items: center; justify-content: center;
  width: 28px; height: 28px;
}
.cell-date.today { background: #10b981; color: white; border-radius: 50%; }
.cell-events { display: flex; flex-direction: column; gap: 2px; }
.event-dot {
  font-size: 11px; padding: 2px 6px; border-radius: 4px;
  cursor: pointer; white-space: nowrap; overflow: hidden; text-overflow: ellipsis;
  display: flex; align-items: center; gap: 3px; transition: opacity 0.2s;
}
.event-dot:hover { opacity: 0.8; }
.event-dot.is-done { opacity: 0.5; text-decoration: line-through; }
.event-type-播种 { background: rgba(16,185,129,0.1); color: #059669; }
.event-type-施肥 { background: rgba(99,102,241,0.1); color: #6366f1; }
.event-type-灌溉 { background: rgba(14,165,233,0.1); color: #0ea5e9; }
.event-type-防治 { background: rgba(239,68,68,0.1); color: #ef4444; }
.event-type-收获 { background: rgba(245,158,11,0.1); color: #d97706; }
.event-type-管理 { background: rgba(139,92,246,0.1); color: #7c3aed; }
.more-events { font-size: 11px; color: #94a3b8; cursor: pointer; padding: 2px 6px; }

/* ===== 弹窗 ===== */
:deep(.detail-dialog .el-dialog), :deep(.add-dialog .el-dialog) { border-radius: 20px; overflow: hidden; }
:deep(.detail-dialog .el-dialog__header), :deep(.add-dialog .el-dialog__header) { padding: 0; margin: 0; border-bottom: none; }
:deep(.detail-dialog .el-dialog__body), :deep(.add-dialog .el-dialog__body) { padding: 0; }
:deep(.detail-dialog .el-dialog__footer), :deep(.add-dialog .el-dialog__footer) { padding: 0 24px 20px; border-top: none; }
.dialog-header { display: flex; align-items: center; gap: 12px; padding: 20px 24px; border-bottom: 1px solid #f1f5f9; }
.dialog-header-icon { width: 40px; height: 40px; border-radius: 12px; display: flex; align-items: center; justify-content: center; flex-shrink: 0; background: rgba(16,185,129,0.1); color: #10b981; }
.dialog-header-icon svg { width: 100%; height: 100%; }
.dialog-title { font-size: 16px; font-weight: 700; color: #0f172a; margin: 0 0 2px; }
.dialog-subtitle { font-size: 12px; color: #94a3b8; margin: 0; }
.event-detail { padding: 20px 24px; display: flex; flex-direction: column; gap: 12px; }
.ed-row { display: flex; align-items: flex-start; gap: 12px; }
.ed-k { font-size: 13px; color: #94a3b8; min-width: 60px; flex-shrink: 0; }
.ed-v { font-size: 14px; color: #1e293b; font-weight: 500; }
.ed-desc { font-size: 13px; color: #475569; margin: 0; line-height: 1.6; flex: 1; }
.type-pill-lg { font-size: 12px; font-weight: 700; padding: 3px 12px; border-radius: 20px; }
.type-pill-lg.type-播种 { background: rgba(16,185,129,0.1); color: #059669; }
.type-pill-lg.type-施肥 { background: rgba(99,102,241,0.1); color: #6366f1; }
.type-pill-lg.type-灌溉 { background: rgba(14,165,233,0.1); color: #0ea5e9; }
.type-pill-lg.type-防治 { background: rgba(239,68,68,0.1); color: #ef4444; }
.type-pill-lg.type-收获 { background: rgba(245,158,11,0.1); color: #d97706; }
.type-pill-lg.type-管理 { background: rgba(139,92,246,0.1); color: #7c3aed; }
.btn-del { color: #ef4444 !important; border: 1px solid rgba(239,68,68,0.3) !important; border-radius: 8px; background: transparent !important; font-weight: 600; }
.btn-submit { background: linear-gradient(135deg, #10b981, #059669) !important; border: none !important; border-radius: 10px; font-weight: 600; color: white !important; }
.add-form { padding: 20px 24px 0; }
</style>
