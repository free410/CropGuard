<template>
  <div class="pesticides-page">
    <!-- Hero 区域 -->
    <div class="hero-section">
      <div class="hero-bg"></div>
      <div class="hero-content">
        <div class="hero-icon">
          <svg viewBox="0 0 48 48" fill="none">
            <circle cx="24" cy="24" r="22" fill="rgba(255,255,255,0.15)" stroke="rgba(255,255,255,0.3)" stroke-width="1.5"/>
            <path d="M24 12L24 36M16 20L24 12L32 20" stroke="white" stroke-width="2" stroke-linecap="round" stroke-linejoin="round"/>
            <path d="M16 30C16 30 20 26 24 30C28 34 32 30 32 30" stroke="white" stroke-width="2" stroke-linecap="round"/>
          </svg>
        </div>
        <div class="hero-text">
          <h1 class="hero-title">用药推荐</h1>
          <p class="hero-sub">根据病害类型推荐合适的农药及使用方法</p>
        </div>
        <div class="hero-actions">
          <el-button class="btn-outline" @click="handleGenerate">导入示例数据</el-button>
        </div>
      </div>
    </div>

    <!-- 主体玻璃卡片 -->
    <div class="glass-card main-card" v-loading="loading">
      <!-- 搜索栏 -->
      <div class="filter-section">
        <div class="search-input-wrap">
          <svg class="search-icon" viewBox="0 0 20 20" fill="currentColor">
            <path fill-rule="evenodd" d="M8 4a4 4 0 100 8 4 4 0 000-8zM2 8a6 6 0 1110.89 3.476l4.817 4.817a1 1 0 01-1.414 1.414l-4.816-4.816A6 6 0 012 8z" clip-rule="evenodd"/>
          </svg>
          <input v-model="searchKeyword" class="search-input" placeholder="输入病害名称搜索农药..." @keyup.enter="fetchList" />
        </div>
        <el-button class="btn-search" @click="fetchList">搜索</el-button>
      </div>

      <!-- 网格 -->
      <div class="grid-section">
        <div v-if="list.length === 0 && !loading" class="empty-state">
          <div class="empty-animation">
            <svg viewBox="0 0 120 100" fill="none" class="empty-svg">
              <circle cx="60" cy="50" r="45" fill="rgba(16,185,129,0.05)" stroke="rgba(16,185,129,0.12)" stroke-width="1.5" stroke-dasharray="5 3"/>
              <path d="M40 30V38M60 30V44M80 30V38" stroke="#10b981" stroke-width="2.5" stroke-linecap="round"/>
              <path d="M36 38h48v22H36z" fill="rgba(16,185,129,0.06)" stroke="rgba(16,185,129,0.2)" stroke-width="1.5" rx="4"/>
            </svg>
          </div>
          <h3 class="empty-title">暂无推荐农药</h3>
          <p class="empty-desc">尝试搜索其他病害名称</p>
        </div>
        <div v-else class="pesticide-grid">
          <div v-for="(p, i) in list" :key="p.id" class="pesticide-card" :style="{ animationDelay: `${i * 50}ms` }">
            <div class="pc-header">
              <div class="pc-type-tag" :class="getTypeClass(p.pesticide_type)">{{ p.pesticide_type || '通用' }}</div>
              <span class="pc-disease">{{ p.disease_name }}</span>
            </div>
            <h3 class="pc-name">{{ p.pesticide_name }}</h3>
            <div class="pc-body">
              <div v-if="p.usage" class="pc-item">
                <div class="pi-label">
                  <svg viewBox="0 0 16 16" fill="currentColor" width="13" height="13">
                    <path d="M2 4a1 1 0 011-1h10a1 1 0 011 1v8a1 1 0 01-1 1H3a1 1 0 01-1-1V4zm1 0v8h10V4H3z"/>
                    <path d="M5 6h6M5 8h4"/>
                  </svg>
                  用法用量
                </div>
                <p class="pi-text">{{ p.usage }}</p>
              </div>
              <div v-if="p.safety_interval" class="pc-item">
                <div class="pi-label warn">
                  <svg viewBox="0 0 16 16" fill="currentColor" width="13" height="13">
                    <path d="M8 1a7 7 0 100 14A7 7 0 008 1zM7 4.5a.5.5 0 011 0v4a.5.5 0 01-1 0v-4zM7.5 10a.5.5 0 000 1h1a.5.5 0 000-1h-1z"/>
                  </svg>
                  安全间隔期
                </div>
                <p class="pi-text">{{ p.safety_interval }}</p>
              </div>
              <div v-if="p.precautions" class="pc-item">
                <div class="pi-label danger">
                  <svg viewBox="0 0 16 16" fill="currentColor" width="13" height="13">
                    <path d="M8.982 1.566a1.13 1.13 0 00-1.96 0L.165 13.233c-.457.778.091 1.767.98 1.767h13.713c.889 0 1.438-.99.98-1.767L8.982 1.566zM8 4c.535 0 .954.462.9.998l-.35 3.507a.552.552 0 01-1.1 0L7.1 4.998A.98.98 0 018 4zm.002 6a1 1 0 110 2 1 1 0 010-2z"/>
                  </svg>
                  注意事项
                </div>
                <p class="pi-text warn">{{ p.precautions }}</p>
              </div>
            </div>
          </div>
        </div>

        <div v-if="pagination.total > 0" class="pagination-row">
          <span class="pagination-info">共 <strong>{{ pagination.total }}</strong> 条农药推荐</span>
          <el-pagination
            v-model:current-page="pagination.page"
            v-model:page-size="pagination.page_size"
            :total="pagination.total"
            :page-sizes="[9, 18, 27]"
            layout="sizes, prev, pager, next"
            @size-change="handleSizeChange"
            @current-change="handlePageChange"
          />
        </div>
      </div>
    </div>
  </div>
</template>

<script setup lang="ts">
import { ref, computed, onMounted } from 'vue'
import { ElMessage } from 'element-plus'
import { pesticideApi, type PesticideItem } from '@/api/pesticide'

const loading = ref(false)
const allList = ref<PesticideItem[]>([])
const searchKeyword = ref('')
const pagination = ref({ page: 1, page_size: 9, total: 0 })

const list = computed(() => {
  const start = (pagination.value.page - 1) * pagination.value.page_size
  const end = start + pagination.value.page_size
  return allList.value.slice(start, end)
})

async function fetchList() {
  loading.value = true
  try {
    const res = await pesticideApi.getList(searchKeyword.value || undefined)
    allList.value = res
    pagination.value.total = res.length
  } catch { ElMessage.error('获取农药列表失败') }
  finally { loading.value = false }
}

function handleSizeChange() {
  pagination.value.page = 1
}

function handlePageChange() {
  // 前端分页不需要额外操作
}

async function handleGenerate() {
  try {
    const res = await pesticideApi.generate()
    ElMessage.success(res.message)
    fetchList()
  } catch { ElMessage.error('生成失败') }
}

function getTypeClass(t: string | null) {
  if (t === '杀菌剂') return 'type-fungi'
  if (t === '杀虫剂') return 'type-insect'
  if (t === '生物农药') return 'type-bio'
  if (t === '除草剂') return 'type-herb'
  return 'type-default'
}

onMounted(() => { fetchList() })
</script>

<style scoped>
.pesticides-page { display: flex; flex-direction: column; gap: 20px; padding-bottom: 32px; }

/* ===== Hero ===== */
.hero-section { position: relative; border-radius: 20px; overflow: hidden; background: linear-gradient(135deg, #064e3b 0%, #047857 50%, #059669 100%); }
.hero-bg { position: absolute; inset: 0; background: radial-gradient(ellipse at 80% 20%, rgba(255,255,255,0.08) 0%, transparent 60%), radial-gradient(ellipse at 20% 80%, rgba(16,185,129,0.3) 0%, transparent 50%); }
.hero-content { position: relative; z-index: 1; padding: 20px 24px; display: flex; align-items: center; gap: 16px; }
.hero-icon { flex-shrink: 0; width: 48px; height: 48px; }
.hero-icon svg { width: 100%; height: 100%; }
.hero-text { flex: 1; display: flex; flex-direction: column; gap: 3px; }
.hero-title { font-size: 20px; font-weight: 800; color: white; margin: 0 0 3px; }
.hero-sub { font-size: 13px; color: rgba(255,255,255,0.65); margin: 0; }
.hero-actions { display: flex; gap: 10px; }
.hero-actions .btn-outline {
  height: 38px; border-radius: 10px; font-weight: 600; font-size: 13px;
  background: transparent !important;
  border: 1px solid rgba(255,255,255,0.25) !important;
  color: rgba(255,255,255,0.8) !important; transition: all 0.2s;
  display: flex; align-items: center; gap: 6px;
}
.hero-actions .btn-outline:hover { background: rgba(255,255,255,0.1) !important; }

/* ===== 玻璃卡片 ===== */
.glass-card { background: white; border-radius: 20px; border: 1px solid rgba(241,245,249,0.8); box-shadow: 0 1px 3px rgba(0,0,0,0.04), 0 4px 16px rgba(0,0,0,0.04); overflow: hidden; }
.main-card { padding: 0; position: relative; }

/* ===== 搜索栏 ===== */
.filter-section { display: flex; align-items: center; gap: 10px; padding: 16px 20px; border-bottom: 1px solid #f1f5f9; background: #fafbfc; }
.search-input-wrap { position: relative; display: flex; align-items: center; flex: 1; max-width: 360px; }
.search-icon { position: absolute; left: 12px; width: 15px; height: 15px; color: #94a3b8; pointer-events: none; z-index: 1; }
.search-input {
  width: 100%;
  height: 40px;
  padding: 0 12px 0 36px;
  border: 1.5px solid #e2e8f0;
  border-radius: 10px;
  font-size: 14px;
  color: #1e293b;
  background: white;
  outline: none;
  transition: all 0.2s;
}
.search-input:focus { border-color: #10b981; box-shadow: 0 0 0 3px rgba(16,185,129,0.1); }
.search-input::placeholder { color: #94a3b8; }
.btn-search {
  height: 40px;
  border-radius: 10px;
  font-size: 14px;
  font-weight: 600;
  background: linear-gradient(135deg, #10b981, #059669) !important;
  border: none !important;
  color: white !important;
  box-shadow: 0 2px 8px rgba(16,185,129,0.25);
  transition: all 0.2s;
  display: flex;
  align-items: center;
  gap: 6px;
}
.btn-search:hover { transform: translateY(-1px); box-shadow: 0 4px 14px rgba(16,185,129,0.35); }

/* ===== 网格 ===== */
.grid-section { padding: 20px; }
.pesticide-grid { display: grid; grid-template-columns: repeat(3, 1fr); gap: 16px; }
.pesticide-card {
  background: white;
  border-radius: 16px;
  border: 1px solid #f1f5f9;
  padding: 20px;
  transition: all 0.3s;
  opacity: 0;
  animation: cardIn 0.4s ease-out forwards;
}
@keyframes cardIn { from { opacity: 0; transform: translateY(8px); } to { opacity: 1; transform: translateY(0); } }
.pesticide-card:hover { transform: translateY(-3px); box-shadow: 0 10px 28px rgba(0,0,0,0.07); border-color: #10b981; }

.pc-header { display: flex; align-items: center; gap: 10px; margin-bottom: 10px; }
.pc-type-tag { font-size: 11px; font-weight: 700; padding: 4px 12px; border-radius: 20px; }
.type-fungi { background: rgba(99,102,241,0.1); color: #6366f1; }
.type-insect { background: rgba(239,68,68,0.1); color: #ef4444; }
.type-bio { background: rgba(16,185,129,0.1); color: #10b981; }
.type-herb { background: rgba(245,158,11,0.1); color: #f59e0b; }
.type-default { background: #f1f5f9; color: #64748b; }
.pc-disease { font-size: 12px; color: #94a3b8; }

.pc-name { font-size: 16px; font-weight: 700; color: #0f172a; margin: 0 0 14px; }
.pc-body { display: flex; flex-direction: column; gap: 12px; }
.pc-item { }
.pi-label {
  display: flex;
  align-items: center;
  gap: 6px;
  font-size: 11px;
  font-weight: 700;
  color: #64748b;
  margin-bottom: 5px;
  text-transform: uppercase;
  letter-spacing: 0.5px;
}
.pi-label.warn { color: #92400e; }
.pi-label.danger { color: #991b1b; }
.pi-text { font-size: 13px; color: #475569; margin: 0; line-height: 1.6; }
.pi-text.warn { color: #7f1d1d; }

/* ===== 空状态 ===== */
.empty-state { display: flex; flex-direction: column; align-items: center; text-align: center; padding: 60px 32px; }
.empty-animation { width: 120px; height: 100px; margin-bottom: 20px; }
.empty-svg { width: 100%; height: 100%; }
.empty-title { font-size: 18px; font-weight: 700; color: #0f172a; margin: 0 0 8px; }
.empty-desc { font-size: 14px; color: #94a3b8; margin: 0; }

/* ===== 分页 ===== */
.pagination-row { display: flex; align-items: center; justify-content: space-between; padding: 16px 20px; border-top: 1px solid #f1f5f9; }
.pagination-info { font-size: 13px; color: #64748b; }
.pagination-info strong { color: #1e293b; font-weight: 700; }
</style>
