<template>
  <div class="analysis-page">
    <!-- Hero 区域 -->
    <div class="hero-section">
      <div class="hero-bg"></div>
      <div class="hero-content">
        <div class="hero-icon">
          <svg viewBox="0 0 48 48" fill="none">
            <circle cx="24" cy="24" r="22" fill="rgba(255,255,255,0.15)" stroke="rgba(255,255,255,0.3)" stroke-width="1.5"/>
            <path d="M8 36V16a2 2 0 012-2h28a2 2 0 012 2v20a2 2 0 01-2 2H10a2 2 0 01-2-2z" fill="rgba(255,255,255,0.1)" stroke="white" stroke-width="1.5" stroke-linejoin="round"/>
            <path d="M14 28l5-6 4 4 6-8 5 6" stroke="white" stroke-width="1.5" stroke-linecap="round" stroke-linejoin="round"/>
          </svg>
        </div>
        <div class="hero-text">
          <h1 class="hero-title">数据分析</h1>
          <p class="hero-sub">多维度统计，掌控病虫害全局趋势</p>
        </div>
      </div>
    </div>

    <!-- 概览卡片 -->
    <div class="overview-row">
      <div v-for="(s, i) in overviewCards" :key="i" class="overview-tile" :style="{ '--accent': s.color }">
        <div class="ov-inner">
          <div class="ov-text">
            <span class="ov-label">{{ s.label }}</span>
            <span class="ov-value">{{ s.value }}</span>
          </div>
          <div class="ov-icon" :style="{ background: s.iconBg }">
            <component :is="s.icon" />
          </div>
        </div>
        <div class="ov-bottom"></div>
      </div>
    </div>

    <!-- 图表区 -->
    <div class="charts-2col">
      <div class="chart-pane">
        <div class="pane-head">
          <div>
            <h3>月度识别趋势</h3>
            <p>各月份识别次数统计</p>
          </div>
        </div>
        <div ref="trendRef" class="chart-box"></div>
      </div>

      <div class="chart-pane">
        <div class="pane-head">
          <div>
            <h3>作物识别分布</h3>
            <p>各作物识别占比</p>
          </div>
        </div>
        <div ref="cropRef" class="chart-box"></div>
      </div>
    </div>

    <div class="charts-2col">
      <div class="chart-pane">
        <div class="pane-head">
          <div>
            <h3>高发病害 TOP10</h3>
            <p>识别次数最多的病害类型</p>
          </div>
        </div>
        <div ref="topRef" class="chart-box"></div>
      </div>

      <div class="chart-pane">
        <div class="pane-head">
          <div>
            <h3>病害严重程度分布</h3>
            <p>轻度、中度、重度占比</p>
          </div>
        </div>
        <div ref="sevRef" class="chart-box"></div>
      </div>
    </div>
  </div>
</template>

<script setup lang="ts">
import { ref, reactive, computed, onMounted, onUnmounted, nextTick, h } from 'vue'
import { statisticsApi, type AnalysisData } from '@/api/statistics'
import * as echarts from 'echarts'

const trendRef = ref<HTMLElement>()
const cropRef = ref<HTMLElement>()
const topRef = ref<HTMLElement>()
const sevRef = ref<HTMLElement>()
let tChart: echarts.ECharts | null = null
let cChart: echarts.ECharts | null = null
let topChart: echarts.ECharts | null = null
let sevChart: echarts.ECharts | null = null

const data = reactive<AnalysisData>({ crop_stats: [], severity_stats: [], monthly_stats: [], top_diseases: [] })

const total = computed(() => data.monthly_stats.reduce((s, i) => s + i.count, 0))
const sevPct = computed(() => {
  const severe = data.severity_stats.find(s => s.name === '重度')
  const totalSev = data.severity_stats.reduce((s, i) => s + i.value, 0)
  return totalSev ? Math.round((severe?.value || 0) / totalSev * 100) : 0
})

const overviewCards = computed(() => [
  { label: '作物种类', value: data.crop_stats.length, color: '#10b981', iconBg: 'rgba(16,185,129,0.1)', icon: () => h('svg', { viewBox: '0 0 24 24', fill: 'none', stroke: '#10b981', 'stroke-width': '1.5' }, [h('path', { d: 'M12 2a10 10 0 100 20 10 10 0 000-20zm0 18a8 8 0 110-16 8 8 0 010 16z' }), h('path', { d: 'M12 8v4l3 3' })]) },
  { label: '高发病害', value: data.top_diseases[0]?.value || 0, color: '#f59e0b', iconBg: 'rgba(245,158,11,0.1)', icon: () => h('svg', { viewBox: '0 0 24 24', fill: 'none', stroke: '#f59e0b', 'stroke-width': '1.5' }, [h('path', { d: 'M10.29 3.86L1.82 18a2 2 0 001.71 3h16.94a2 2 0 001.71-3L13.71 3.86a2 2 0 00-3.42 0z' }), h('path', { d: 'M12 9v4m0 4h.01' })]) },
  { label: '总识别次数', value: total.value, color: '#6366f1', iconBg: 'rgba(99,102,241,0.1)', icon: () => h('svg', { viewBox: '0 0 24 24', fill: 'none', stroke: '#6366f1', 'stroke-width': '1.5' }, [h('path', { d: 'M9 19v-6a2 2 0 00-2-2H5a2 2 0 00-2 2v6a2 2 0 002 2h2a2 2 0 002-2zm0 0V9a2 2 0 012-2h2a2 2 0 012 2v10m-6 0a2 2 0 002 2h2a2 2 0 002-2m0 0V5a2 2 0 012-2h2a2 2 0 012 2v14a2 2 0 01-2 2h-2a2 2 0 01-2-2z' })]) },
  { label: '重度占比', value: sevPct.value + '%', color: '#ef4444', iconBg: 'rgba(239,68,68,0.1)', icon: () => h('svg', { viewBox: '0 0 24 24', fill: 'none', stroke: '#ef4444', 'stroke-width': '1.5' }, [h('circle', { cx: '12', cy: '12', r: '10' }), h('path', { d: 'M12 8v4m0 4h.01' })]) },
])

async function fetchData() {
  try {
    const res = await statisticsApi.getAnalysis()
    Object.assign(data, res)
    await nextTick()
    initCharts()
  } catch (e) { console.error(e) }
}

const COLORS = ['#10b981', '#6366f1', '#f59e0b', '#ef4444', '#8b5cf6', '#ec4899']

function initCharts() {
  if (trendRef.value) {
    tChart = echarts.init(trendRef.value)
    tChart.setOption({
      tooltip: { trigger: 'axis', backgroundColor: 'rgba(255,255,255,0.96)', borderColor: '#e5e7eb', textStyle: { color: '#1f2937', fontSize: 13 } },
      grid: { left: '2%', right: '4%', bottom: '2%', top: '8%', containLabel: true },
      xAxis: { type: 'category', data: data.monthly_stats.map(i => i.month), axisLine: { show: false }, axisTick: { show: false }, axisLabel: { color: '#9ca3af', fontSize: 12, margin: 10 } },
      yAxis: { type: 'value', axisLine: { show: false }, axisTick: { show: false }, splitLine: { lineStyle: { color: '#f3f4f6', type: 'dashed' } }, axisLabel: { color: '#9ca3af', fontSize: 12 } },
      series: [{ type: 'bar', data: data.monthly_stats.map(i => i.count), itemStyle: { color: new echarts.graphic.LinearGradient(0, 0, 0, 1, [{ offset: 0, color: '#10b981' }, { offset: 1, color: '#a7f3d0' }]), borderRadius: [6, 6, 0, 0] }, barWidth: '50%' }]
    })
  }

  if (cropRef.value) {
    cChart = echarts.init(cropRef.value)
    cChart.setOption({
      tooltip: { trigger: 'item', backgroundColor: 'rgba(255,255,255,0.96)', borderColor: '#e5e7eb', textStyle: { color: '#1f2937', fontSize: 13 }, formatter: '{b}: {c}次 ({d}%)' },
      legend: { orient: 'vertical', right: '3%', top: 'center', itemWidth: 10, itemHeight: 10, itemGap: 14, textStyle: { color: '#6b7280', fontSize: 13 } },
      series: [{ type: 'pie', radius: ['38%', '68%'], center: ['28%', '50%'], avoidLabelOverlap: false, itemStyle: { borderRadius: 8, borderColor: '#fff', borderWidth: 3 }, label: { show: false }, emphasis: { label: { show: true, fontSize: 14, fontWeight: '600', color: '#1f2937' } }, data: data.crop_stats.map((i, idx) => ({ value: i.value, name: i.name, itemStyle: { color: COLORS[idx % COLORS.length] } })) }]
    })
  }

  if (topRef.value) {
    topChart = echarts.init(topRef.value)
    const top = data.top_diseases.slice(0, 10)
    topChart.setOption({
      tooltip: { trigger: 'axis', backgroundColor: 'rgba(255,255,255,0.96)', borderColor: '#e5e7eb', textStyle: { color: '#1f2937', fontSize: 13 } },
      grid: { left: '2%', right: '10%', bottom: '2%', top: '8%', containLabel: true },
      xAxis: { type: 'value', axisLine: { show: false }, axisTick: { show: false }, splitLine: { lineStyle: { color: '#f3f4f6', type: 'dashed' } }, axisLabel: { color: '#9ca3af', fontSize: 12 } },
      yAxis: { type: 'category', data: top.map(i => i.name).reverse(), axisLine: { show: false }, axisTick: { show: false }, axisLabel: { color: '#6b7280', fontSize: 12 } },
      series: [{ type: 'bar', data: top.map(i => i.value).reverse(), itemStyle: { color: new echarts.graphic.LinearGradient(0, 0, 1, 0, [{ offset: 0, color: '#10b981' }, { offset: 1, color: '#6ee7b7' }]), borderRadius: [0, 6, 6, 0] }, barWidth: '55%' }]
    })
  }

  if (sevRef.value) {
    sevChart = echarts.init(sevRef.value)
    const sevC: Record<string, string> = { '轻度': '#10b981', '中度': '#f59e0b', '重度': '#ef4444' }
    sevChart.setOption({
      tooltip: { trigger: 'item', backgroundColor: 'rgba(255,255,255,0.96)', borderColor: '#e5e7eb', textStyle: { color: '#1f2937', fontSize: 13 }, formatter: '{b}: {c}次 ({d}%)' },
      legend: { bottom: '3%', itemWidth: 10, itemHeight: 10, itemGap: 16, textStyle: { color: '#6b7280', fontSize: 13 } },
      series: [{ type: 'pie', radius: ['35%', '65%'], center: ['50%', '45%'], itemStyle: { borderRadius: 8, borderColor: '#fff', borderWidth: 3 }, label: { show: true, formatter: '{b}\n{c}次', fontSize: 13, color: '#374151' }, data: data.severity_stats.map(i => ({ value: i.value, name: i.name, itemStyle: { color: sevC[i.name] || '#9ca3af' } })) }]
    })
  }
}

function resize() { tChart?.resize(); cChart?.resize(); topChart?.resize(); sevChart?.resize() }

onMounted(() => { fetchData(); window.addEventListener('resize', resize) })
onUnmounted(() => { window.removeEventListener('resize', resize); tChart?.dispose(); cChart?.dispose(); topChart?.dispose(); sevChart?.dispose() })
</script>

<style scoped>
.analysis-page { display: flex; flex-direction: column; gap: 20px; padding-bottom: 32px; }

/* ===== Hero ===== */
.hero-section {
  position: relative;
  border-radius: 20px;
  overflow: hidden;
  background: linear-gradient(135deg, #1e3a5f 0%, #1e40af 40%, #3b82f6 100%);
}
.hero-bg {
  position: absolute;
  inset: 0;
  background:
    radial-gradient(ellipse at 80% 20%, rgba(255,255,255,0.08) 0%, transparent 60%),
    radial-gradient(ellipse at 20% 80%, rgba(59,130,246,0.3) 0%, transparent 50%);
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

/* ===== 概览 ===== */
.overview-row { display: grid; grid-template-columns: repeat(4, 1fr); gap: 14px; }
.overview-tile {
  background: white;
  border-radius: 16px;
  border: 1px solid rgba(241,245,249,0.9);
  overflow: hidden;
  transition: all 0.3s;
  position: relative;
  box-shadow: 0 1px 3px rgba(0,0,0,0.04);
}
.overview-tile:hover { transform: translateY(-3px); box-shadow: 0 12px 32px rgba(0,0,0,0.08); }
.overview-tile::before { content: ''; position: absolute; top: 0; left: 0; right: 0; height: 3px; background: var(--accent); }
.ov-inner { display: flex; align-items: center; justify-content: space-between; padding: 20px; }
.ov-label { display: block; font-size: 12px; color: #94a3b8; margin-bottom: 6px; font-weight: 500; }
.ov-value { display: block; font-size: 28px; font-weight: 800; color: #0f172a; line-height: 1; }
.ov-icon { width: 46px; height: 46px; border-radius: 14px; display: flex; align-items: center; justify-content: center; }
.ov-icon svg { width: 22px; height: 22px; }

/* ===== 图表 ===== */
.charts-2col { display: grid; grid-template-columns: 1fr 1fr; gap: 14px; }
.chart-pane {
  background: white;
  border-radius: 16px;
  border: 1px solid rgba(241,245,249,0.9);
  padding: 20px 24px;
  box-shadow: 0 1px 3px rgba(0,0,0,0.04);
  transition: box-shadow 0.3s;
}
.chart-pane:hover { box-shadow: 0 4px 8px rgba(0,0,0,0.04), 0 12px 32px rgba(0,0,0,0.06); }
.pane-head { margin-bottom: 16px; }
.pane-head h3 { font-size: 15px; font-weight: 700; color: #0f172a; margin: 0 0 3px; }
.pane-head p { font-size: 12px; color: #94a3b8; margin: 0; }
.chart-box { width: 100%; height: 260px; }
</style>
