<template>
  <div class="dashboard">
    <!-- Hero 标题区 -->
    <div class="hero-section">
      <div class="hero-bg"></div>
      <div class="hero-content">
        <div class="hero-icon">
          <svg viewBox="0 0 48 48" fill="none">
            <circle cx="24" cy="24" r="22" fill="rgba(255,255,255,0.15)" stroke="rgba(255,255,255,0.3)" stroke-width="1.5"/>
            <rect x="10" y="20" width="28" height="18" rx="4" fill="rgba(255,255,255,0.15)" stroke="white" stroke-width="1.5"/>
            <path d="M16 28l4-4 3 3 5-6 4 5" stroke="white" stroke-width="1.5" stroke-linecap="round" stroke-linejoin="round"/>
            <circle cx="36" cy="14" r="6" fill="#10b981" stroke="white" stroke-width="1.5"/>
            <path d="M36 11v3.5M36 16.5v.5" stroke="white" stroke-width="1.5" stroke-linecap="round"/>
          </svg>
        </div>
        <div class="hero-text">
          <h1 class="hero-title">数据概览</h1>
          <p class="hero-sub">实时监测 · {{ currentDate }}</p>
        </div>
        <div class="live-dot-wrap">
          <span class="live-pulse"></span>
          <span>实时</span>
        </div>
      </div>
    </div>

    <!-- 统计卡片 -->
    <div class="stats-wrapper">
      <div class="stats-row">
        <div v-for="(s, i) in statCards" :key="i" class="stat-card"
          :style="{
            '--accent': s.accentColor,
            '--icon-bg': s.iconBg,
          }">
          <div class="sc-icon">
            <component :is="s.icon" />
          </div>
          <div class="sc-value" :style="{ color: s.accentColor }">{{ getStatVal(s) }}</div>
          <div class="sc-label">{{ s.label }}</div>
        </div>
      </div>
    </div>

    <!-- 主内容区 -->
    <div class="main-grid">
      <!-- 左列 -->
      <div class="col-left">
        <!-- 识别趋势 -->
        <div class="glass-card card-trend">
          <div class="card-header">
            <div class="card-title">
              <span class="ct-main">识别趋势</span>
              <span class="ct-sub">近 7 天每日识别量</span>
            </div>
            <div class="card-tag green">
              <el-icon><TrendCharts /></el-icon> 折线图
            </div>
          </div>
          <div ref="trendRef" class="chart-area"></div>
        </div>

        <!-- 近期记录 -->
        <div class="glass-card card-records">
          <div class="card-header">
            <div class="card-title">
              <span class="ct-main">近期记录</span>
              <span class="ct-sub">最新识别数据</span>
            </div>
          </div>
          <div class="section-tabs">
            <button v-for="tab in ['识别记录', '识别图集']" :key="tab"
              class="tab-btn" :class="{ active: activeTab === tab }"
              @click="activeTab = tab">{{ tab }}</button>
          </div>

          <!-- 识别记录 -->
          <div v-show="activeTab === '识别记录'" class="record-list">
            <div v-if="recentRecords.length === 0" class="empty-box">
              <svg viewBox="0 0 48 48" fill="none" class="empty-svg">
                <rect x="8" y="8" width="32" height="32" rx="8" stroke="#cbd5e1" stroke-width="1.5" stroke-dasharray="4 3"/>
                <path d="M16 24h16M16 18h10M16 30h6" stroke="#cbd5e1" stroke-width="1.5" stroke-linecap="round"/>
              </svg>
              <span>暂无识别记录</span>
              <router-link to="/detect" class="go-link">去识别 →</router-link>
            </div>
            <div v-else class="record-grid">
              <div class="rec-row" v-for="r in recentRecords" :key="r.id">
                <div class="rec-img">
                  <el-image v-if="r.image_url" :src="r.image_url" fit="cover" class="rimg"
                    :preview-src-list="[r.image_url]" :preview-teleported="true" />
                  <div v-else class="rimg-ph">
                    <svg viewBox="0 0 20 20" fill="currentColor" width="16" height="16">
                      <path fill-rule="evenodd" d="M4 3a2 2 0 00-2 2v10a2 2 0 002 2h12a2 2 0 002-2V5a2 2 0 00-2-2H4zm12 12H4l4-8 3 6 2-4 3 6z" clip-rule="evenodd"/>
                    </svg>
                  </div>
                </div>
                <div class="rec-body">
                  <div class="rec-name">
                    <span class="crop-tag">{{ r.crop_name }}</span>
                    <span class="disease-name">{{ r.disease_name }}</span>
                  </div>
                  <div class="rec-meta">
                    <div class="mini-bar">
                      <div class="mini-fill" :style="{ width: r.confidence + '%', background: confColor(r.confidence) }"></div>
                    </div>
                    <span class="conf-num" :style="{ color: confColor(r.confidence) }">{{ r.confidence }}%</span>
                    <span class="sev-tag" :class="sevClass(r.severity)">{{ r.severity }}</span>
                    <span class="rec-time">{{ fmtDate(r.create_time) }}</span>
                  </div>
                </div>
              </div>
            </div>
          </div>

          <!-- 识别图集 -->
          <div v-show="activeTab === '识别图集'" class="gallery-wrap">
            <div v-if="galleryImages.length === 0" class="empty-box">
              <svg viewBox="0 0 48 48" fill="none" class="empty-svg">
                <rect x="8" y="8" width="32" height="32" rx="8" stroke="#cbd5e1" stroke-width="1.5" stroke-dasharray="4 3"/>
                <path d="M16 20h16M16 28h8" stroke="#cbd5e1" stroke-width="1.5" stroke-linecap="round"/>
              </svg>
              <span>暂无识别图片</span>
            </div>
            <div v-else class="gallery-grid">
              <div class="gallery-item" v-for="(g, idx) in galleryImages" :key="g.id">
                <el-image :src="g.image_url" fit="cover" class="gimg"
                  :preview-src-list="galleryImages.map(x => x.image_url)"
                  :preview-teleported="true" :initial-index="idx" />
                <div class="gmask">
                  <span class="gcrop">{{ g.crop_name }}</span>
                  <span class="gdisease">{{ g.disease_name }}</span>
                </div>
              </div>
            </div>
          </div>
        </div>
      </div>

      <!-- 右列 -->
      <div class="col-right">
        <!-- 月度趋势 -->
        <div class="glass-card card-right">
          <div class="card-hd">
            <span class="hd-title">月度趋势</span>
            <span class="hd-sub">近6月识别量</span>
          </div>
          <div ref="monthRef" class="chart-month"></div>
        </div>

        <!-- 严重程度 -->
        <div class="glass-card card-right card-right-grow">
          <div class="card-hd">
            <span class="hd-title">严重程度</span>
            <span class="hd-sub">按风险等级分布</span>
          </div>
          <div ref="sevRef" class="chart-sev"></div>
        </div>

        <!-- 病害统计 -->
        <div class="glass-card card-right card-right-list">
          <div class="card-hd">
            <span class="hd-title">病害统计</span>
            <span class="hd-sub">按识别量排序</span>
          </div>
          <div class="disease-list">
            <div v-if="diseaseStats.length === 0" class="empty-line">
              <span>暂无数据</span>
            </div>
            <div v-else class="dl-row" v-for="(d, i) in diseaseStats.slice(0, 6)" :key="d.name">
              <span class="dl-num" :style="{ color: rankColors[i], background: rankColors[i] + '18' }">{{ i + 1 }}</span>
              <span class="dl-name">{{ d.name }}</span>
              <div class="dl-bar">
                <div class="dl-fill" :style="{ width: (d.value / maxDiseaseVal * 100) + '%', background: rankColors[i] }"></div>
              </div>
              <span class="dl-val" :style="{ color: rankColors[i] }">{{ d.value }}</span>
            </div>
          </div>
        </div>
      </div>
    </div>
  </div>
</template>

<script setup lang="ts">
import { ref, computed, onMounted, onUnmounted, nextTick } from 'vue'
import { statisticsApi } from '@/api/statistics'
import * as echarts from 'echarts'
import {
  Calendar, TrendCharts, Timer, Picture, FolderOpened,
  DocumentChecked, Warning, Collection, Star, DataLine
} from '@element-plus/icons-vue'

const currentDate = ref('')
const trendRef = ref<HTMLElement>()
const pieRef = ref<HTMLElement>()
const sevRef = ref<HTMLElement>()
const monthRef = ref<HTMLElement>()
let trendChart: echarts.ECharts | null = null
let pieChart: echarts.ECharts | null = null
let sevChart: echarts.ECharts | null = null
let monthChart: echarts.ECharts | null = null

const activeTab = ref('识别记录')

const totalDetections = ref(0)
const todayDetections = ref(0)
const weekDetections = ref(0)
const yesterdayDetections = ref(0)
const weekGrowth = ref(0)
const diseaseCount = ref(0)
const highRiskCount = ref(0)
const recentRecords = ref<any[]>([])
const diseaseStats = ref<any[]>([])
const trendData = ref<any[]>([])
const galleryImages = ref<any[]>([])
const severityStats = ref<any[]>([])
const topDiseases = ref<any[]>([])
const monthlyStats = ref<any[]>([])
const cropStats = ref<any[]>([])

const rankColors = ['#ef4444','#f97316','#eab308','#10b981','#06b6d4','#6366f1','#8b5cf6','#ec4899']
const cropRankColors = ['#10b981','#6366f1','#f59e0b','#ef4444','#06b6d4','#8b5cf6']
const maxRankVal = computed(() => {
  const vals = topDiseases.value.map((d: any) => d.value)
  return vals.length > 0 ? Math.max(...vals) : 1
})
const topCrops = computed(() => [...cropStats.value].sort((a, b) => b.value - a.value).slice(0, 6))
const maxCropVal = computed(() => {
  const vals = topCrops.value.map((c: any) => c.value)
  return vals.length > 0 ? Math.max(...vals) : 1
})
const maxDiseaseVal = computed(() => {
  const vals = diseaseStats.value.map((d: any) => d.value)
  return vals.length > 0 ? Math.max(...vals) : 1
})

function updateDate() {
  const now = new Date()
  currentDate.value = now.toLocaleDateString('zh-CN', { month: '2-digit', day: '2-digit', weekday: 'short' })
}

const statCards = [
  { label: '累计识别', key: 'total', barMax: 500, icon: DocumentChecked, iconBg: 'rgba(52,211,153,0.1)', accentColor: '#10b981', trendUp: true },
  { label: '今日识别', key: 'today', barMax: 50, icon: Timer, iconBg: 'rgba(99,102,241,0.1)', accentColor: '#6366f1', trendUp: false },
  { label: '本周识别', key: 'week', barMax: 300, icon: DataLine, iconBg: 'rgba(6,182,212,0.1)', accentColor: '#06b6d4', trendUp: true },
  { label: '昨日识别', key: 'yesterday', barMax: 300, icon: Calendar, iconBg: 'rgba(168,85,247,0.1)', accentColor: '#a855f7', trendUp: false },
  { label: '本周增长', key: 'growth', barMax: 200, icon: TrendCharts, iconBg: 'rgba(249,115,22,0.1)', accentColor: '#f97316', trendUp: true },
  { label: '病害种类', key: 'disease', barMax: 200, icon: Collection, iconBg: 'rgba(245,158,11,0.1)', accentColor: '#f59e0b', trendUp: false },
  { label: '高风险预警', key: 'highRisk', barMax: 50, icon: Warning, iconBg: 'rgba(239,68,68,0.1)', accentColor: '#ef4444', trendUp: true },
  { label: '识别作物', key: 'crop', barMax: 50, icon: Star, iconBg: 'rgba(14,165,233,0.1)', accentColor: '#0ea5e9', trendUp: false },
]

function getStatVal(s: typeof statCards[0]): string {
  const map: Record<string, any> = {
    total: totalDetections.value, today: todayDetections.value,
    week: weekDetections.value, yesterday: yesterdayDetections.value,
    growth: weekGrowth.value, disease: diseaseCount.value,
    highRisk: highRiskCount.value, crop: 0,
  }
  const v = map[s.key]
  if (s.key === 'growth') return v + '%'
  return String(v ?? 0)
}

function barPct(s: typeof statCards[0]): string {
  const map: Record<string, any> = {
    total: totalDetections.value, today: todayDetections.value,
    week: weekDetections.value, yesterday: yesterdayDetections.value,
    growth: weekGrowth.value, disease: diseaseCount.value,
    highRisk: highRiskCount.value, crop: 0,
  }
  const v = Number(map[s.key] ?? 0)
  return Math.min((v / s.barMax) * 100, 100).toFixed(1)
}

async function fetchStats() {
  try {
    const res = await statisticsApi.getDashboard()
    totalDetections.value = res.total_detections
    todayDetections.value = res.today_detections
    weekDetections.value = res.week_detections
    yesterdayDetections.value = res.yesterday_detections
    weekGrowth.value = res.week_growth
    diseaseCount.value = res.disease_count
    highRiskCount.value = res.high_risk_count
    recentRecords.value = res.recent_records || []
    diseaseStats.value = res.disease_stats || []
    trendData.value = res.trend_data || []
    galleryImages.value = res.gallery_images || []
    severityStats.value = res.severity_stats || []
    cropStats.value = res.crop_stats || []
    topDiseases.value = res.top_diseases || []
    monthlyStats.value = res.monthly_stats || []
    await nextTick()
    await nextTick()
    initCharts()
  } catch (e) { console.error('fetchStats error:', e) }
}

function initCharts() {
  if (trendRef.value) {
    if (!trendChart) trendChart = echarts.init(trendRef.value)
    const dates = trendData.value.map((d: any) => d.date.slice(5))
    const counts = trendData.value.map((d: any) => d.count)
    trendChart.setOption({
      tooltip: { trigger: 'axis', backgroundColor: 'rgba(255,255,255,0.97)', borderColor: '#e5e7eb', textStyle: { color: '#1f2937', fontSize: 12 }, formatter: (p: any) => `${p[0].axisValue}<br/><b>${p[0].value}</b> 次` },
      grid: { left: '1%', right: '2%', bottom: '1%', top: '8%', containLabel: true },
      xAxis: { type: 'category', data: dates, axisLine: { show: false }, axisTick: { show: false }, axisLabel: { color: '#9ca3af', fontSize: 11, margin: 6 } },
      yAxis: { type: 'value', axisLine: { show: false }, axisTick: { show: false }, splitLine: { lineStyle: { color: '#f3f4f6', type: 'dashed' } }, axisLabel: { color: '#9ca3af', fontSize: 11 } },
      series: [{ type: 'line', data: counts, smooth: 0.4, symbol: 'circle', symbolSize: 7, lineStyle: { color: '#10b981', width: 2.5 }, itemStyle: { color: '#10b981' },
        areaStyle: { color: new echarts.graphic.LinearGradient(0, 0, 0, 1, [{ offset: 0, color: 'rgba(16,185,129,0.2)' }, { offset: 1, color: 'rgba(16,185,129,0.01)' }]) },
        emphasis: { scale: true, scaleSize: 12 } }]
    })
  }

  if (pieRef.value) {
    if (!pieChart) pieChart = echarts.init(pieRef.value)
    const colors = ['#10b981','#6366f1','#f59e0b','#ef4444','#8b5cf6','#ec4899','#06b6d4','#f97316']
    const pieData = diseaseStats.value.map((item: any, idx: number) => ({
      value: item.value, name: item.name,
      itemStyle: { color: colors[idx % colors.length] }
    }))
    pieChart.setOption({
      tooltip: { trigger: 'item', backgroundColor: 'rgba(255,255,255,0.97)', borderColor: '#e5e7eb', textStyle: { color: '#1f2937', fontSize: 12 }, formatter: '{b}: {c}次 ({d}%)' },
      legend: { orient: 'vertical', right: '3%', top: 'center', itemWidth: 10, itemHeight: 10, itemGap: 10, textStyle: { color: '#6b7280', fontSize: 12 }, icon: 'circle' },
      series: [{ type: 'pie', radius: ['30%', '62%'], center: ['38%', '50%'], itemStyle: { borderRadius: 6, borderColor: '#fff', borderWidth: 3 }, label: { show: false },
        emphasis: { label: { show: true, fontSize: 13, fontWeight: '700', color: '#1f2937' } },
        data: pieData }],
      backgroundColor: 'transparent'
    })
  }

  if (sevRef.value) {
    if (!sevChart) sevChart = echarts.init(sevRef.value)
    const sevColors = { '轻度': '#10b981', '中度': '#f59e0b', '重度': '#ef4444' }
    const sevData = severityStats.value.length > 0
      ? severityStats.value.map((s: any) => ({ name: s.name, value: s.value, itemStyle: { color: sevColors[s.name as keyof typeof sevColors] || '#94a3b8' } }))
      : [{ name: '暂无数据', value: 1, itemStyle: { color: '#f1f5f9' } }]
    sevChart.setOption({
      tooltip: { trigger: 'item', backgroundColor: 'rgba(255,255,255,0.97)', borderColor: '#e5e7eb', textStyle: { color: '#1f2937', fontSize: 12 }, formatter: '{b}: {c}次 ({d}%)' },
      series: [{
        type: 'pie',
        radius: ['38%', '72%'],
        center: ['50%', '50%'],
        itemStyle: { borderRadius: 6, borderColor: '#fff', borderWidth: 3 },
        label: { show: false },
        data: sevData,
        emphasis: { scale: true, scaleSize: 8 }
      }],
      legend: { show: false },
      backgroundColor: 'transparent'
    })
  }

  if (monthRef.value) {
    if (!monthChart) monthChart = echarts.init(monthRef.value)
    const months = monthlyStats.value.map((m: any) => m.month.slice(5))
    const counts = monthlyStats.value.map((m: any) => m.count)
    monthChart.setOption({
      tooltip: { trigger: 'axis', backgroundColor: 'rgba(255,255,255,0.97)', borderColor: '#e5e7eb', textStyle: { color: '#1f2937', fontSize: 12 }, formatter: (p: any) => `${p[0].axisValue}<br/><b>${p[0].value}</b> 次` },
      grid: { left: '0%', right: '0%', bottom: '0%', top: '10%' },
      xAxis: { type: 'category', data: months, axisLine: { show: false }, axisTick: { show: false }, axisLabel: { color: '#9ca3af', fontSize: 11, margin: 6 } },
      yAxis: { type: 'value', axisLine: { show: false }, axisTick: { show: false }, splitLine: { lineStyle: { color: '#f3f4f6', type: 'dashed' } }, axisLabel: { color: '#9ca3af', fontSize: 11 } },
      series: [{ type: 'line', data: counts, smooth: 0.4, symbol: 'circle', symbolSize: 6,
        lineStyle: { color: '#6366f1', width: 2.5 },
        itemStyle: { color: '#6366f1' },
        areaStyle: { color: new echarts.graphic.LinearGradient(0, 0, 0, 1, [
          { offset: 0, color: 'rgba(99,102,241,0.25)' },
          { offset: 1, color: 'rgba(99,102,241,0.02)' }
        ]) }
      }]
    })
  }
}

function confColor(v: number) {
  if (v >= 85) return '#ef4444'
  if (v >= 70) return '#f59e0b'
  return '#10b981'
}

function sevClass(s: string) {
  if (s === '重度') return 'sev-h'
  if (s === '中度') return 'sev-m'
  return 'sev-l'
}

function fmtDate(d: string) {
  return new Date(d).toLocaleString('zh-CN', { month: '2-digit', day: '2-digit', hour: '2-digit', minute: '2-digit' })
}

function resize() {
  trendChart?.resize()
  pieChart?.resize()
  sevChart?.resize()
  monthChart?.resize()
}

onMounted(() => {
  updateDate()
  fetchStats()
  window.addEventListener('resize', resize)
})

onUnmounted(() => {
  window.removeEventListener('resize', resize)
  trendChart?.dispose()
  pieChart?.dispose()
  sevChart?.dispose()
  monthChart?.dispose()
})
</script>

<style scoped>
.dashboard {
  display: flex;
  flex-direction: column;
  gap: 16px;
  height: 100%;
  min-height: 0;
  width: 100%;
}

/* ===== Hero 区域 ===== */
.hero-section {
  position: relative;
  border-radius: 20px;
  overflow: hidden;
  flex-shrink: 0;
  background: linear-gradient(135deg, #064e3b 0%, #047857 40%, #059669 70%, #10b981 100%);
}
.hero-bg {
  position: absolute;
  inset: 0;
  background:
    radial-gradient(ellipse at 80% 20%, rgba(255,255,255,0.08) 0%, transparent 60%),
    radial-gradient(ellipse at 20% 80%, rgba(16,185,129,0.3) 0%, transparent 50%);
}
.hero-content {
  position: relative;
  z-index: 1;
  padding: 18px 24px;
  display: flex;
  align-items: center;
  gap: 16px;
}
.hero-icon { flex-shrink: 0; width: 48px; height: 48px; }
.hero-icon svg { width: 100%; height: 100%; }
.hero-text { flex: 1; display: flex; flex-direction: column; gap: 2px; }
.hero-title { font-size: 20px; font-weight: 800; color: white; margin: 0 0 2px; letter-spacing: -0.3px; }
.hero-sub { font-size: 12px; color: rgba(255,255,255,0.6); margin: 0; white-space: nowrap; }
.live-dot-wrap {
  display: flex; align-items: center; gap: 6px;
  background: rgba(255,255,255,0.1); border: 1px solid rgba(255,255,255,0.2);
  padding: 5px 12px; border-radius: 20px;
  font-size: 11px; color: white; font-weight: 600;
}
.live-pulse {
  width: 7px; height: 7px; background: #a7f3d0; border-radius: 50%;
  animation: livePulse 2s ease-in-out infinite;
}
@keyframes livePulse {
  0%, 100% { opacity: 1; transform: scale(1); }
  50% { opacity: 0.4; transform: scale(0.7); }
}

/* ===== 统计卡片 ===== */
.stats-wrapper {
  flex-shrink: 0;
  width: 100%;
}
.stats-row {
  display: grid;
  grid-template-columns: repeat(8, 1fr);
  gap: 10px;
}
.stat-card {
  background: white;
  border-radius: 14px;
  border: 1px solid rgba(226, 232, 240, 0.8);
  padding: 12px 8px 10px;
  display: flex;
  flex-direction: column;
  align-items: center;
  gap: 4px;
  transition: all 0.3s;
  box-shadow: 0 2px 8px rgba(0,0,0,0.04);
  cursor: default;
  position: relative;
  overflow: hidden;
}
.stat-card:hover {
  transform: translateY(-2px);
  box-shadow: 0 6px 20px rgba(0,0,0,0.1);
  border-color: var(--accent);
}
.stat-card::after {
  content: '';
  position: absolute;
  top: 0; left: 0; right: 0;
  height: 3px;
  background: var(--accent);
  transform: scaleX(0);
  transition: transform 0.3s;
}
.stat-card:hover::after { transform: scaleX(1); }
.sc-icon {
  width: 34px; height: 34px;
  border-radius: 10px;
  display: flex; align-items: center; justify-content: center;
  font-size: 14px;
  background: var(--icon-bg);
  color: var(--accent);
}
.sc-value {
  font-size: 20px;
  font-weight: 800;
  letter-spacing: -0.5px;
  line-height: 1;
  text-align: center;
}
.sc-label {
  font-size: 11px;
  color: #94a3b8;
  font-weight: 600;
  text-align: center;
  white-space: nowrap;
}

/* 响应式 */
@media (max-width: 1200px) {
  .stats-row { grid-template-columns: repeat(4, 1fr); }
}
@media (max-width: 700px) {
  .stats-row { grid-template-columns: repeat(2, 1fr); }
}
@media (max-width: 400px) {
  .stats-row { grid-template-columns: 1fr; }
}

/* ===== 主内容区 ===== */
.main-grid {
  display: grid;
  grid-template-columns: 60fr 40fr;
  grid-template-rows: 1fr;
  gap: 14px;
  flex: 1;
  min-height: 0;
  overflow: hidden;
}
.col-left { display: flex; flex-direction: column; gap: 14px; min-height: 0; overflow: hidden; }
.col-right { display: flex; flex-direction: column; gap: 10px; min-height: 0; overflow: hidden; }

/* ===== 玻璃卡片 ===== */
.glass-card {
  background: white;
  border-radius: 16px;
  border: 1px solid rgba(241,245,249,0.8);
  box-shadow: 0 1px 3px rgba(0,0,0,0.04), 0 4px 16px rgba(0,0,0,0.04);
  padding: 14px 16px;
  overflow: hidden;
  display: flex;
  flex-direction: column;
}

/* ===== 卡片头部 ===== */
.card-header {
  display: flex;
  align-items: center;
  justify-content: space-between;
  margin-bottom: 12px;
  flex-shrink: 0;
}
.card-title { display: flex; align-items: baseline; gap: 8px; }
.ct-main { font-size: 14px; font-weight: 700; color: #1e293b; }
.ct-sub { font-size: 11px; color: #94a3b8; }
.card-tag {
  font-size: 11px;
  padding: 3px 10px;
  border-radius: 20px;
  font-weight: 600;
  display: flex;
  align-items: center;
  gap: 4px;
}
.card-tag.green { background: rgba(16,185,129,0.1); color: #059669; }

/* ===== 右列卡片 ===== */
.card-right { flex-shrink: 0; }
.card-right-grow { flex: 1; min-height: 0; }
.card-right-list { flex-shrink: 0; }
.chart-month { width: 100%; height: 100px; flex-shrink: 0; }
.chart-sev { width: 100%; flex: 1; min-height: 0; }
.card-hd { display: flex; align-items: baseline; gap: 8px; margin-bottom: 10px; }
.hd-title { font-size: 14px; font-weight: 700; color: #1e293b; }
.hd-sub { font-size: 11px; color: #94a3b8; }

/* ===== 病害统计列表 ===== */
.disease-list { flex: 1; min-height: 0; overflow-y: auto; display: flex; flex-direction: column; gap: 9px; }
.disease-list::-webkit-scrollbar { width: 3px; }
.disease-list::-webkit-scrollbar-thumb { background: #e2e8f0; border-radius: 3px; }
.dl-row { display: flex; align-items: center; gap: 8px; }
.dl-num { width: 20px; height: 20px; border-radius: 6px; font-size: 10px; font-weight: 700; color: white; display: flex; align-items: center; justify-content: center; flex-shrink: 0; }
.dl-name { font-size: 12px; font-weight: 500; color: #475569; width: 80px; flex-shrink: 0; overflow: hidden; text-overflow: ellipsis; white-space: nowrap; }
.dl-bar { flex: 1; height: 6px; background: #f1f5f9; border-radius: 6px; overflow: hidden; }
.dl-fill { height: 100%; border-radius: 6px; transition: width 0.8s ease; }
.dl-val { font-size: 12px; font-weight: 700; width: 30px; text-align: right; flex-shrink: 0; }
.empty-line { display: flex; align-items: center; justify-content: center; padding: 20px; color: #94a3b8; font-size: 12px; }

/* ===== Tab切换 ===== */
.section-tabs {
  display: flex; gap: 4px; margin-bottom: 12px; flex-shrink: 0;
  background: #f8fafc; border-radius: 10px; padding: 4px;
}
.tab-btn {
  flex: 1; padding: 7px 12px; border: none; background: transparent;
  border-radius: 8px; font-size: 12px; font-weight: 500; color: #64748b;
  cursor: pointer; transition: all 0.2s;
}
.tab-btn.active { background: white; color: #0f172a; font-weight: 600; box-shadow: 0 1px 4px rgba(0,0,0,0.08); }

/* ===== 识别记录 ===== */
.record-list { flex: 1; min-height: 0; overflow: hidden; display: flex; flex-direction: column; }
.record-grid {
  display: grid;
  grid-template-columns: 1fr 1fr;
  gap: 10px;
  overflow-y: auto;
  flex: 1;
  align-content: start;
}
.record-grid::-webkit-scrollbar { width: 4px; }
.record-grid::-webkit-scrollbar-thumb { background: #e2e8f0; border-radius: 4px; }
.rec-row {
  display: flex; align-items: center; gap: 10px;
  padding: 10px 12px; border-radius: 10px; border: 1px solid #f1f5f9;
  transition: all 0.2s;
}
.rec-row:hover { border-color: #10b981; background: #f0fdf4; }
.rec-img { width: 44px; height: 44px; border-radius: 8px; overflow: hidden; flex-shrink: 0; }
.rimg { width: 100%; height: 100%; display: block; }
.rimg-ph { width: 100%; height: 100%; background: #f8fafc; display: flex; align-items: center; justify-content: center; color: #cbd5e1; }
.rec-body { flex: 1; min-width: 0; }
.rec-name { display: flex; align-items: center; gap: 6px; margin-bottom: 4px; flex-wrap: wrap; }
.crop-tag {
  font-size: 9px; font-weight: 600; background: rgba(16,185,129,0.1); color: #10b981;
  padding: 1px 7px; border-radius: 20px;
}
.disease-name { font-size: 12px; font-weight: 600; color: #1e293b; }
.rec-meta { display: flex; align-items: center; gap: 6px; }
.mini-bar { width: 50px; height: 4px; background: #f1f5f9; border-radius: 2px; overflow: hidden; }
.mini-fill { height: 100%; border-radius: 2px; }
.conf-num { font-size: 10px; font-weight: 700; }
.sev-tag { font-size: 9px; font-weight: 600; padding: 1px 7px; border-radius: 20px; }
.sev-tag.sev-l { background: rgba(16,185,129,0.1); color: #10b981; }
.sev-tag.sev-m { background: rgba(245,158,11,0.1); color: #f59e0b; }
.sev-tag.sev-h { background: rgba(239,68,68,0.1); color: #ef4444; }
.rec-time { font-size: 10px; color: #94a3b8; margin-left: auto; white-space: nowrap; }

/* ===== 空状态 ===== */
.empty-box {
  display: flex;
  flex-direction: column;
  align-items: center;
  justify-content: center;
  padding: 32px 16px;
  gap: 10px;
  color: #94a3b8;
  font-size: 13px;
  flex: 1;
}
.empty-svg { width: 48px; height: 48px; opacity: 0.5; }
.go-link { font-size: 13px; color: #10b981; font-weight: 600; text-decoration: none; }
.go-link:hover { text-decoration: underline; }

/* ===== 图库 ===== */
.gallery-wrap { flex: 1; min-height: 0; overflow: hidden; display: flex; flex-direction: column; }
.gallery-grid {
  display: grid;
  grid-template-columns: repeat(auto-fill, minmax(90px, 1fr));
  gap: 10px;
  overflow-y: auto;
  flex: 1;
  align-content: start;
}
.gallery-grid::-webkit-scrollbar { width: 4px; }
.gallery-grid::-webkit-scrollbar-thumb { background: #e2e8f0; border-radius: 4px; }
.gallery-item {
  position: relative; border-radius: 10px; overflow: hidden;
  cursor: pointer; transition: transform 0.2s; aspect-ratio: 1;
}
.gallery-item:hover { transform: scale(1.05); }
.gimg { width: 100%; height: 100%; display: block; }
.gmask {
  position: absolute; bottom: 0; left: 0; right: 0;
  background: linear-gradient(to top, rgba(0,0,0,0.65) 0%, transparent 100%);
  padding: 8px 6px 5px; display: flex; flex-direction: column; gap: 1px;
}
.gcrop { font-size: 8px; color: rgba(255,255,255,0.7); }
.gdisease { font-size: 9px; color: white; font-weight: 600; overflow: hidden; text-overflow: ellipsis; white-space: nowrap; }

/* ===== 图表 ===== */
.chart-area { width: 100%; height: 160px; flex-shrink: 0; }
</style>
