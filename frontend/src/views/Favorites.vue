<template>
  <div class="favs-page">
    <!-- Hero 区域 -->
    <div class="hero-section">
      <div class="hero-bg"></div>
      <div class="hero-content">
        <div class="hero-icon">
          <svg viewBox="0 0 48 48" fill="none">
            <circle cx="24" cy="24" r="22" fill="rgba(255,255,255,0.15)" stroke="rgba(255,255,255,0.3)" stroke-width="1.5"/>
            <path d="M24 40l-1.97-1.49C10.4 29.37 6 25.47 6 20c0-6.627 5.373-12 12-12 4.08 0 7.768 2.023 10 5.143C27.232 10.023 30.92 8 35 8c6.627 0 12 5.373 12 12 0 5.47-4.4 9.37-16.03 18.51L24 40z" fill="rgba(245,158,11,0.3)" stroke="#facc15" stroke-width="1.5"/>
          </svg>
        </div>
        <div class="hero-text">
          <h1 class="hero-title">我的收藏</h1>
          <p class="hero-sub">收藏的病害知识和识别记录，方便快速查阅</p>
        </div>
      </div>
    </div>

    <!-- 主体玻璃卡片 -->
    <div class="glass-card main-card" v-loading="loading">
      <div v-if="favorites.length === 0 && !loading" class="empty-state">
        <div class="empty-animation">
          <svg viewBox="0 0 120 100" fill="none" class="empty-svg">
            <circle cx="60" cy="50" r="45" fill="rgba(245,158,11,0.05)" stroke="rgba(245,158,11,0.12)" stroke-width="1.5" stroke-dasharray="5 3"/>
            <path d="M60 35l-1.57-1.19C44.8 25.89 38 21.47 38 16c0-5.523 4.477-10 10-10 3.4 0 6.473 1.686 8 4.286C59.527 7.686 62.6 6 66 6c5.523 0 10 4.477 10 10 0 5.47-6.8 9.89-20.43 17.81L60 35z" fill="rgba(245,158,11,0.08)" stroke="rgba(245,158,11,0.25)" stroke-width="1.5"/>
          </svg>
        </div>
        <h3 class="empty-title">暂无收藏内容</h3>
        <p class="empty-desc">在知识库或识别历史中点击收藏按钮添加</p>
        <router-link to="/knowledge" class="btn-goto">去知识库看看</router-link>
      </div>

      <div v-else class="favs-list">
        <div v-for="f in favorites" :key="f.id" class="fav-item">
          <div class="fav-icon">
            <svg viewBox="0 0 20 20" fill="currentColor" width="18" height="18">
              <path d="M9.049 2.927c.3-.921 1.603-.921 1.902 0l1.07 3.292a1 1 0 00.95.69h3.462c.969 0 1.371 1.24.588 1.81l-2.8 2.034a1 1 0 00-.364 1.118l1.07 3.292c.3.921-.755 1.688-1.54 1.118l-2.8-2.034a1 1 0 00-1.175 0l-2.8 2.034c-.784.57-1.838-.197-1.539-1.118l1.07-3.292a1 1 0 00-.364-1.118L2.98 8.72c-.783-.57-.38-1.81.588-1.81h3.461a1 1 0 00.951-.69l1.07-3.292z"/>
            </svg>
          </div>
          <div v-if="f.image_url" class="fav-img">
            <el-image :src="f.image_url" fit="cover" class="fav-thumb" :preview-src-list="[f.image_url]" :preview-teleported="true" />
          </div>
          <div class="fav-info">
            <span class="fav-type">{{ f.disease_id ? '病害知识' : '识别记录' }}</span>
            <span class="fav-name">{{ f.title || '未知' }}</span>
            <span class="fav-sub">{{ f.subtitle || '' }}</span>
          </div>
          <span class="fav-time">{{ fmtDate(f.create_time) }}</span>
          <button class="btn-remove" @click="handleRemove(f.id)">
            <svg viewBox="0 0 20 20" fill="currentColor" width="14" height="14">
              <path fill-rule="evenodd" d="M4.293 4.293a1 1 0 011.414 0L10 8.586l4.293-4.293a1 1 0 111.414 1.414L11.414 10l4.293 4.293a1 1 0 01-1.414 1.414L10 11.414l-4.293 4.293a1 1 0 01-1.414-1.414L8.586 10 4.293 5.707a1 1 0 010-1.414z" clip-rule="evenodd"/>
            </svg>
            取消收藏
          </button>
        </div>
      </div>
    </div>
  </div>
</template>

<script setup lang="ts">
import { ref, onMounted } from 'vue'
import { ElMessage } from 'element-plus'
import { favoriteApi, type FavoriteItem } from '@/api/favorite'

const loading = ref(false)
const favorites = ref<FavoriteItem[]>([])

async function fetchFavorites() {
  loading.value = true
  try { const res = await favoriteApi.getList(); favorites.value = res.items } catch { ElMessage.error('获取收藏失败') }
  finally { loading.value = false }
}

async function handleRemove(id: number) {
  try { await favoriteApi.remove(id); ElMessage.success('已取消收藏'); fetchFavorites() } catch { ElMessage.error('操作失败') }
}

function fmtDate(d: string) { return new Date(d).toLocaleDateString('zh-CN') }

onMounted(() => { fetchFavorites() })
</script>

<style scoped>
.favs-page { display: flex; flex-direction: column; gap: 20px; padding-bottom: 32px; }

/* ===== Hero ===== */
.hero-section { position: relative; border-radius: 20px; overflow: hidden; background: linear-gradient(135deg, #92400e 0%, #b45309 50%, #d97706 100%); }
.hero-bg { position: absolute; inset: 0; background: radial-gradient(ellipse at 80% 20%, rgba(255,255,255,0.08) 0%, transparent 60%), radial-gradient(ellipse at 20% 80%, rgba(245,158,11,0.3) 0%, transparent 50%); }
.hero-content { position: relative; z-index: 1; padding: 20px 24px; display: flex; align-items: center; gap: 16px; }
.hero-icon { flex-shrink: 0; width: 48px; height: 48px; }
.hero-icon svg { width: 100%; height: 100%; }
.hero-text { flex: 1; }
.hero-title { font-size: 20px; font-weight: 800; color: white; margin: 0 0 3px; }
.hero-sub { font-size: 13px; color: rgba(255,255,255,0.65); margin: 0; }

/* ===== 玻璃卡片 ===== */
.glass-card { background: white; border-radius: 20px; border: 1px solid rgba(241,245,249,0.8); box-shadow: 0 1px 3px rgba(0,0,0,0.04), 0 4px 16px rgba(0,0,0,0.04); overflow: hidden; }
.main-card { padding: 0; position: relative; }

/* ===== 收藏列表 ===== */
.favs-list { padding: 0; }
.fav-item {
  display: flex;
  align-items: center;
  gap: 14px;
  padding: 14px 20px;
  border-bottom: 1px solid #f8fafc;
  transition: background 0.2s;
}
.fav-item:hover { background: #fafbfc; }
.fav-item:last-child { border-bottom: none; }

.fav-icon {
  width: 40px; height: 40px;
  background: rgba(245,158,11,0.1);
  border-radius: 10px;
  display: flex;
  align-items: center;
  justify-content: center;
  color: #f59e0b;
  flex-shrink: 0;
}

.fav-img {
  width: 48px; height: 48px;
  border-radius: 10px;
  overflow: hidden;
  flex-shrink: 0;
  box-shadow: 0 2px 8px rgba(0,0,0,0.08);
}
.fav-thumb { width: 100%; height: 100%; display: block; }

.fav-info {
  flex: 1;
  display: flex;
  flex-direction: column;
  gap: 3px;
  min-width: 0;
}
.fav-type {
  font-size: 11px; font-weight: 600;
  color: #f59e0b;
  background: rgba(245,158,11,0.1);
  display: inline-block;
  padding: 2px 10px;
  border-radius: 20px;
  width: fit-content;
}
.fav-name { font-size: 14px; font-weight: 600; color: #1e293b; }
.fav-sub { font-size: 12px; color: #94a3b8; }

.fav-time { font-size: 12px; color: #94a3b8; white-space: nowrap; flex-shrink: 0; }

.btn-remove {
  display: flex;
  align-items: center;
  gap: 5px;
  font-size: 12px;
  font-weight: 600;
  padding: 6px 12px;
  border-radius: 8px;
  border: 1px solid rgba(239,68,68,0.25);
  background: transparent;
  color: #ef4444;
  cursor: pointer;
  flex-shrink: 0;
  transition: all 0.2s;
}
.btn-remove:hover { background: rgba(239,68,68,0.08); }

/* ===== 空状态 ===== */
.empty-state {
  display: flex;
  flex-direction: column;
  align-items: center;
  text-align: center;
  padding: 80px 32px;
}
.empty-animation { width: 120px; height: 100px; margin-bottom: 20px; }
.empty-svg { width: 100%; height: 100%; }
.empty-title { font-size: 18px; font-weight: 700; color: #0f172a; margin: 0 0 8px; }
.empty-desc { font-size: 14px; color: #94a3b8; margin: 0 0 24px; }
.btn-goto {
  background: linear-gradient(135deg, #f59e0b, #d97706) !important;
  border: none !important;
  color: white !important;
  border-radius: 10px;
  font-weight: 600;
  font-size: 14px;
  padding: 10px 28px;
  text-decoration: none;
  display: inline-flex;
  align-items: center;
  gap: 6px;
  box-shadow: 0 4px 14px rgba(245,158,11,0.3);
  transition: all 0.2s;
}
.btn-goto:hover { transform: translateY(-1px); box-shadow: 0 6px 20px rgba(245,158,11,0.4); }
</style>
