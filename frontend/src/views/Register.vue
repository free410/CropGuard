<template>
  <div class="login-root">
    <div class="bg-canvas">
      <div class="bg-orb orb-a"></div>
      <div class="bg-orb orb-b"></div>
      <div class="bg-orb orb-c"></div>
      <div class="bg-orb orb-d"></div>
      <div class="bg-grid-overlay"></div>
    </div>

    <div class="login-wrap">
      <!-- 左侧展示区 -->
      <div class="showcase-panel">
        <div class="showcase-inner">
          <div class="showcase-logo">
            <div class="logo-leaf">
              <svg viewBox="0 0 40 40" fill="none">
                <path d="M20 4C20 4 6 12 6 24C6 30.627 12.373 36 20 36C27.627 36 34 30.627 34 24C34 12 20 4 20 4Z" fill="url(#leafGradR)" />
                <path d="M20 14C20 14 12 19 12 26C12 29.314 15.686 32 20 32C24.314 32 28 29.314 28 26C28 19 20 14 20 14Z" fill="rgba(255,255,255,0.3)" />
                <circle cx="20" cy="24" r="3.5" fill="white" />
                <defs>
                  <linearGradient id="leafGradR" x1="6" y1="4" x2="34" y2="36">
                    <stop stop-color="rgba(52,211,153,0.8)" />
                    <stop offset="1" stop-color="rgba(16,185,129,0.4)" />
                  </linearGradient>
                </defs>
              </svg>
            </div>
            <div class="logo-text-group">
              <span class="logo-title">CropGuard</span>
              <span class="logo-sub">AI 智能病虫害监测平台</span>
            </div>
          </div>

          <div class="showcase-hero">
            <h1 class="hero-title">
              开启您的<br/>智能农业之旅
            </h1>
            <p class="hero-desc">
              注册账号，免费使用 AI 病虫害识别系统，守护农作物健康，提高农业生产效率
            </p>
          </div>

          <div class="feature-stack">
            <div class="feature-card" v-for="(f, i) in features" :key="i">
              <div class="fc-icon" :style="{ background: f.iconBg }">
                <component :is="f.icon" />
              </div>
              <div class="fc-text">
                <h4>{{ f.title }}</h4>
                <p>{{ f.desc }}</p>
              </div>
            </div>
          </div>

          <div class="showcase-stats">
            <div class="stat-chip" v-for="(s, i) in stats" :key="i">
              <span class="sc-value">{{ s.value }}</span>
              <span class="sc-label">{{ s.label }}</span>
            </div>
          </div>
        </div>
      </div>

      <!-- 右侧注册表单 -->
      <div class="form-panel">
        <div class="form-card">
          <div class="card-glow"></div>
          <div class="form-top">
            <div class="form-icon-wrap">
              <svg viewBox="0 0 32 32" fill="none">
                <circle cx="16" cy="11" r="6" stroke="rgba(52,211,153,0.6)" stroke-width="1.5"/>
                <path d="M6 28c0-5.523 4.477-10 10-10s10 4.477 10 10" stroke="rgba(52,211,153,0.6)" stroke-width="1.5"/>
                <path d="M26 20l2 2 4-4" stroke="#34d399" stroke-width="2" stroke-linecap="round" stroke-linejoin="round"/>
              </svg>
            </div>
            <h2>创建账号</h2>
            <p>开启您的智能识别之旅</p>
          </div>

          <el-form ref="formRef" :model="form" :rules="rules" size="large" @submit.prevent="handleRegister">
            <div class="field-group">
              <label class="field-label">
                <svg viewBox="0 0 20 20" fill="none" stroke="currentColor" stroke-width="1.5">
                  <path d="M10 9a3 3 0 100-6 3 3 0 000 6zM6 8a6 6 0 1112 0A6 6 0 016 8z"/>
                </svg>
                用户名
              </label>
              <el-input v-model="form.username" placeholder="请输入用户名（3-20位）" clearable />
            </div>

            <div class="field-group">
              <label class="field-label">
                <svg viewBox="0 0 20 20" fill="none" stroke="currentColor" stroke-width="1.5">
                  <path d="M10 1a4 4 0 00-4 4v3H4a1 1 0 00-1 1v8a1 1 0 001 1h12a1 1 0 001-1v-8a1 1 0 00-1-1h-2V5a4 4 0 00-4-4z"/>
                </svg>
                密码
              </label>
              <el-input v-model="form.password" type="password" placeholder="请输入密码（至少6位）" show-password />
            </div>

            <div class="field-group">
              <label class="field-label">
                <svg viewBox="0 0 20 20" fill="none" stroke="currentColor" stroke-width="1.5">
                  <path d="M9 12l2 2 4-4m5.618-4.016A11.955 11.955 0 0112 2.944a11.955 11.955 0 01-8.618 3.04A12.02 12.02 0 003 9c0 5.591 3.824 10.29 9 11.622 5.176-1.332 9-6.03 9-11.622 0-1.042-.133-2.052-.382-3.016z"/>
                </svg>
                确认密码
              </label>
              <el-input v-model="form.confirmPassword" type="password" placeholder="请再次输入密码" show-password />
            </div>

            <div class="field-group">
              <label class="field-label">
                <svg viewBox="0 0 20 20" fill="none" stroke="currentColor" stroke-width="1.5">
                  <path d="M2 3a1 1 0 011-1h2.153a1 1 0 01.986.836l.74 4.364a1 1 0 01-.54 1.06L8.5 9.898V13a6 6 0 0012 0V9.828l2.16 1.273a1 1 0 01.533 1.044l.74 4.41a1 1 0 01-.436 1.058L15 19.004l-2.049-.384a1 1 0 01-.63-.63l-.384-2.05-2.67 1.334-2.67-1.334-.384 2.05a1 1 0 01-.63.63L3.436 19.05a1 1 0 01-1.058-.436l.74-4.41a1 1 0 011.06-.54l4.364.74V3z"/>
                </svg>
                手机号
              </label>
              <el-input v-model="form.phone" placeholder="请输入手机号（可选）" clearable />
            </div>

            <el-button type="primary" class="login-btn" :loading="loading" @click="handleRegister">
              <span v-if="!loading">注 册</span>
              <span v-else>注册中...</span>
            </el-button>
          </el-form>

          <div class="form-bottom">
            <span>已有账号？</span>
            <router-link to="/login">立即登录</router-link>
          </div>
        </div>
      </div>
    </div>
  </div>
</template>

<script setup lang="ts">
import { ref, reactive, h } from 'vue'
import { useRouter } from 'vue-router'
import { ElMessage, FormInstance, FormRules } from 'element-plus'
import { useUserStore } from '@/stores/user'

const router = useRouter()
const userStore = useUserStore()
const formRef = ref<FormInstance>()
const loading = ref(false)

const form = reactive({ username: '', password: '', confirmPassword: '', phone: '' })

const validateConfirmPassword = (rule: any, value: string, callback: any) => {
  if (value !== form.password) { callback(new Error('两次输入的密码不一致')); return }
  callback()
}

const rules: FormRules = {
  username: [
    { required: true, message: '请输入用户名', trigger: 'blur' },
    { min: 3, max: 20, message: '用户名长度在 3 到 20 个字符', trigger: 'blur' }
  ],
  password: [
    { required: true, message: '请输入密码', trigger: 'blur' },
    { min: 6, message: '密码至少6位', trigger: 'blur' }
  ],
  confirmPassword: [
    { required: true, message: '请再次输入密码', trigger: 'blur' },
    { validator: validateConfirmPassword, trigger: 'blur' }
  ],
  phone: [{ pattern: /^1[3-9]\d{9}$/, message: '请输入正确的手机号', trigger: 'blur' }]
}

async function handleRegister() {
  if (!formRef.value) return
  await formRef.value.validate(async (valid) => {
    if (!valid) return
    loading.value = true
    try {
      await userStore.register(form.username, form.password, form.phone || undefined)
      ElMessage.success('注册成功，欢迎加入！')
      router.push('/dashboard')
    } catch {
      ElMessage.error('注册失败，用户名可能已存在')
    } finally {
      loading.value = false
    }
  })
}

const IconAI = () => h('svg', { viewBox: '0 0 24 24', fill: 'none', stroke: 'currentColor', 'stroke-width': '1.5' }, [
  h('path', { d: 'M9.663 17h4.673M12 3v1m6.364 1.636l-.707.707M21 12h-1M4 12H3m3.343-5.657l-.707-.707m2.828 9.9a5 5 0 117.072 0l-.548.547A3.374 3.374 0 0014 18.469V19a2 2 0 11-4 0v-.531c0-.895-.356-1.754-.988-2.386l-.548-.547z' })
])
const IconBook = () => h('svg', { viewBox: '0 0 24 24', fill: 'none', stroke: 'currentColor', 'stroke-width': '1.5' }, [
  h('path', { d: 'M12 6.25278V19.2528M12 6.25278C10.8321 5.47686 9.24649 5 7.5 5C5.75351 5 4.16789 5.47686 3 6.25278V19.2528C4.16789 18.4769 5.75351 18 7.5 18C9.24649 18 10.8321 18.4769 12 19.2528M12 6.25278C13.1679 5.47686 14.7535 5 16.5 5C18.2465 5 19.8321 5.47686 21 6.25278V19.2528C19.8321 18.4769 18.2465 18 16.5 18C14.7535 18 13.1679 18.4769 12 19.2528' })
])
const IconChart = () => h('svg', { viewBox: '0 0 24 24', fill: 'none', stroke: 'currentColor', 'stroke-width': '1.5' }, [
  h('path', { d: 'M9 19v-6a2 2 0 00-2-2H5a2 2 0 00-2 2v6a2 2 0 002 2h2a2 2 0 002-2zm0 0V9a2 2 0 012-2h2a2 2 0 012 2v10m-6 0a2 2 0 002 2h2a2 2 0 002-2m0 0V5a2 2 0 012-2h2a2 2 0 012 2v14a2 2 0 01-2 2h-2a2 2 0 01-2-2z' })
])

const features = [
  { title: '免费使用', desc: '注册即享全部功能，无任何收费', icon: IconAI, iconBg: 'rgba(52,211,153,0.15)' },
  { title: '数据安全', desc: '您的数据将得到严格保护', icon: IconBook, iconBg: 'rgba(99,102,241,0.15)' },
  { title: '持续更新', desc: '模型和知识库持续优化升级', icon: IconChart, iconBg: 'rgba(245,158,11,0.15)' },
]
const stats = [
  { value: '免费', label: '注册使用' },
  { value: '24/7', label: '在线服务' },
  { value: '即时', label: 'AI 响应' },
]
</script>

<style scoped>
.login-root {
  position: relative;
  min-height: 100vh;
  overflow: hidden;
  background: #060d08;
}
.bg-canvas { position: fixed; inset: 0; z-index: 0; }
.bg-orb { position: absolute; border-radius: 50%; filter: blur(90px); }
.orb-a { width: 700px; height: 700px; background: radial-gradient(circle, rgba(16,185,129,0.25) 0%, transparent 70%); top: -200px; right: -100px; animation: orbFloat 25s ease-in-out infinite; }
.orb-b { width: 500px; height: 500px; background: radial-gradient(circle, rgba(16,185,129,0.15) 0%, transparent 70%); bottom: -150px; left: -50px; animation: orbFloat 30s ease-in-out infinite reverse; }
.orb-c { width: 400px; height: 400px; background: radial-gradient(circle, rgba(99,102,241,0.12) 0%, transparent 70%); top: 40%; left: 30%; animation: orbFloat 20s ease-in-out infinite; animation-delay: -5s; }
.orb-d { width: 300px; height: 300px; background: radial-gradient(circle, rgba(245,158,11,0.1) 0%, transparent 70%); bottom: 20%; right: 20%; animation: orbFloat 22s ease-in-out infinite reverse; animation-delay: -10s; }
.bg-grid-overlay { position: absolute; inset: 0; background-image: linear-gradient(rgba(52,211,153,0.03) 1px, transparent 1px), linear-gradient(90deg, rgba(52,211,153,0.03) 1px, transparent 1px); background-size: 50px 50px; }
@keyframes orbFloat { 0%, 100% { transform: translate(0,0) scale(1); } 25% { transform: translate(40px,-30px) scale(1.05); } 50% { transform: translate(-20px,40px) scale(0.95); } 75% { transform: translate(30px,20px) scale(1.02); } }
.login-wrap { position: relative; z-index: 1; display: flex; min-height: 100vh; }
.showcase-panel { flex: 1.2; display: flex; align-items: center; justify-content: center; padding: 60px; }
.showcase-inner { max-width: 500px; width: 100%; }
.showcase-logo { display: flex; align-items: center; gap: 16px; margin-bottom: 56px; }
.logo-leaf { width: 52px; height: 52px; background: rgba(16,185,129,0.1); border: 1px solid rgba(52,211,153,0.2); border-radius: 16px; display: flex; align-items: center; justify-content: center; backdrop-filter: blur(8px); }
.logo-leaf svg { width: 32px; height: 32px; }
.logo-text-group { display: flex; flex-direction: column; gap: 2px; }
.logo-title { font-size: 22px; font-weight: 800; color: white; letter-spacing: 1px; }
.logo-sub { font-size: 12px; color: rgba(255,255,255,0.4); }
.showcase-hero { margin-bottom: 48px; }
.hero-title { font-size: 46px; font-weight: 800; color: white; line-height: 1.2; margin: 0 0 20px; letter-spacing: -0.5px; }
.hero-desc { font-size: 15px; color: rgba(255,255,255,0.45); line-height: 1.8; margin: 0; max-width: 400px; }
.feature-stack { display: flex; flex-direction: column; gap: 16px; margin-bottom: 48px; }
.feature-card { display: flex; align-items: center; gap: 16px; padding: 16px 20px; background: rgba(255,255,255,0.03); border: 1px solid rgba(255,255,255,0.07); border-radius: 14px; backdrop-filter: blur(8px); transition: all 0.3s; }
.feature-card:hover { background: rgba(255,255,255,0.06); border-color: rgba(52,211,153,0.2); transform: translateX(6px); }
.fc-icon { width: 44px; height: 44px; border-radius: 12px; display: flex; align-items: center; justify-content: center; flex-shrink: 0; color: rgba(52,211,153,0.9); }
.fc-icon svg { width: 22px; height: 22px; }
.fc-text h4 { font-size: 14px; font-weight: 600; color: white; margin: 0 0 2px; }
.fc-text p { font-size: 12px; color: rgba(255,255,255,0.4); margin: 0; }
.showcase-stats { display: flex; gap: 32px; }
.stat-chip { display: flex; flex-direction: column; gap: 2px; }
.sc-value { font-size: 24px; font-weight: 800; color: #34d399; }
.sc-label { font-size: 12px; color: rgba(255,255,255,0.35); }
.form-panel { width: 520px; flex-shrink: 0; display: flex; align-items: center; justify-content: center; padding: 40px; }
.form-card { width: 100%; max-width: 420px; background: rgba(255,255,255,0.04); border: 1px solid rgba(255,255,255,0.08); border-radius: 24px; padding: 40px 36px; backdrop-filter: blur(20px); position: relative; overflow: hidden; }
.card-glow { position: absolute; top: 0; left: 50%; transform: translateX(-50%); width: 200px; height: 1px; background: linear-gradient(90deg, transparent, rgba(52,211,153,0.6), transparent); }
.form-top { text-align: center; margin-bottom: 32px; }
.form-icon-wrap { width: 48px; height: 48px; background: rgba(16,185,129,0.1); border: 1px solid rgba(52,211,153,0.2); border-radius: 14px; display: flex; align-items: center; justify-content: center; margin: 0 auto 16px; }
.form-icon-wrap svg { width: 28px; height: 28px; }
.form-top h2 { font-size: 24px; font-weight: 700; color: white; margin: 0 0 6px; }
.form-top p { font-size: 13px; color: rgba(255,255,255,0.35); margin: 0; }
.field-group { margin-bottom: 16px; }
.field-label { display: flex; align-items: center; gap: 6px; font-size: 12px; font-weight: 500; color: rgba(255,255,255,0.5); margin-bottom: 8px; text-transform: uppercase; letter-spacing: 0.5px; }
.field-label svg { width: 14px; height: 14px; }
.field-group :deep(.el-input__wrapper) { background: rgba(255,255,255,0.05) !important; border: 1px solid rgba(255,255,255,0.1) !important; border-radius: 12px !important; box-shadow: none !important; height: 50px; padding: 0 16px; transition: all 0.2s; }
.field-group :deep(.el-input__wrapper:hover) { border-color: rgba(52,211,153,0.4) !important; background: rgba(255,255,255,0.07) !important; }
.field-group :deep(.el-input__wrapper.is-focus) { border-color: #10b981 !important; background: rgba(16,185,129,0.05) !important; box-shadow: 0 0 0 3px rgba(16,185,129,0.1) !important; }
.field-group :deep(.el-input__inner) { color: white !important; font-size: 14px; }
.field-group :deep(.el-input__inner::placeholder) { color: rgba(255,255,255,0.25) !important; }
.field-group :deep(.el-input__prefix .el-icon) { color: rgba(255,255,255,0.3); }
.login-btn { width: 100%; height: 52px; border-radius: 14px; font-size: 15px; font-weight: 600; letter-spacing: 2px; border: none; margin-top: 8px; background: linear-gradient(135deg, #10b981 0%, #059669 100%) !important; box-shadow: 0 4px 20px rgba(16,185,129,0.3), 0 0 0 1px rgba(52,211,153,0.2) inset; transition: all 0.3s; }
.login-btn:hover { transform: translateY(-2px); box-shadow: 0 8px 30px rgba(16,185,129,0.4), 0 0 0 1px rgba(52,211,153,0.3) inset; }
.form-bottom { text-align: center; margin-top: 20px; font-size: 13px; color: rgba(255,255,255,0.3); }
.form-bottom a { color: #34d399; font-weight: 500; text-decoration: none; margin-left: 4px; transition: color 0.2s; }
.form-bottom a:hover { color: #6ee7b7; }
@media (max-width: 1024px) { .showcase-panel { display: none; } .form-panel { width: 100%; } }
</style>
