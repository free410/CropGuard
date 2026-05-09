<template>
  <div class="detect-page">
    <!-- 顶部 Hero 区域 -->
    <div class="hero-section">
      <div class="hero-bg"></div>
      <div class="hero-content">
        <div class="hero-icon">
          <svg viewBox="0 0 48 48" fill="none">
            <circle cx="24" cy="24" r="22" fill="rgba(255,255,255,0.15)" stroke="rgba(255,255,255,0.3)" stroke-width="1.5"/>
            <path d="M24 8C24 8 12 16 12 27C12 33.627 17.373 39 24 39C30.627 39 36 33.627 36 27C36 16 24 8 24 8Z" fill="rgba(255,255,255,0.25)" stroke="white" stroke-width="1.5"/>
            <circle cx="24" cy="26" r="5" fill="white" opacity="0.9"/>
            <path d="M24 14C24 14 16 20 16 27C16 30.314 19.686 33 24 33C28.314 33 32 30.314 32 27C32 20 24 14 24 14Z" fill="rgba(255,255,255,0.4)"/>
          </svg>
        </div>
        <div class="hero-text">
          <h1 class="hero-title">AI 病虫害智能识别</h1>
          <p class="hero-sub">上传农作物叶片图片，AI 将自动分析病虫害类型、严重程度，并给出科学防治建议</p>
        </div>
        <div class="hero-stats">
          <div class="stat-item">
            <span class="stat-num">53</span>
            <span class="stat-label">病虫害类别</span>
          </div>
          <div class="stat-divider"></div>
          <div class="stat-item">
            <span class="stat-num">10</span>
            <span class="stat-label">支持作物</span>
          </div>
          <div class="stat-divider"></div>
          <div class="stat-item">
            <span class="stat-num">3s</span>
            <span class="stat-label">识别速度</span>
          </div>
        </div>
      </div>
    </div>

    <!-- 主体区域 -->
    <div class="main-content">
      <!-- 左侧：上传面板 -->
      <div class="left-column">
        <div class="glass-card upload-card">
          <!-- 卡片标题 -->
          <div class="card-title-row">
            <div class="card-icon">
              <svg viewBox="0 0 20 20" fill="currentColor">
                <path fill-rule="evenodd" d="M4 3a2 2 0 00-2 2v10a2 2 0 002 2h12a2 2 0 002-2V5a2 2 0 00-2-2H4zm12 12H4l4-8 3 6 2-4 3 6z" clip-rule="evenodd"/>
              </svg>
            </div>
            <div>
              <h3 class="card-title">上传图片</h3>
              <p class="card-subtitle">支持 JPG、PNG、WebP，单张不超过 10MB</p>
            </div>
          </div>

          <!-- 上传区域 -->
          <div
            class="upload-zone"
            :class="{ 'has-image': !!previewUrl, 'drag-over': isDragOver }"
            @dragover.prevent="isDragOver = true"
            @dragleave.prevent="isDragOver = false"
            @drop.prevent="handleDrop"
            @click="!previewUrl && $refs.uploadInput.click()"
          >
            <input
              ref="uploadInput"
              type="file"
              accept="image/jpeg,image/png,image/jpg,image/webp"
              style="display:none"
              @change="handleFileInput"
            />

            <!-- 空状态 -->
            <transition name="fade" mode="out-in">
              <div v-if="!previewUrl" key="idle" class="upload-idle">
                <div class="upload-graphic">
                  <svg viewBox="0 0 120 100" fill="none">
                    <!-- 背景装饰圆 -->
                    <circle cx="60" cy="50" r="45" fill="rgba(16,185,129,0.06)" stroke="rgba(16,185,129,0.15)" stroke-width="1.5" stroke-dasharray="5 3"/>
                    <circle cx="60" cy="50" r="32" fill="rgba(16,185,129,0.08)"/>
                    <!-- 图片框 -->
                    <rect x="38" y="28" width="44" height="36" rx="6" fill="rgba(16,185,129,0.12)" stroke="#10b981" stroke-width="1.5"/>
                    <!-- 照片内容 -->
                    <path d="M42 50L52 40L60 48L70 38L78 46" stroke="#10b981" stroke-width="1.5" stroke-linecap="round" stroke-linejoin="round"/>
                    <circle cx="50" cy="36" r="2.5" fill="#10b981"/>
                    <!-- 上箭头 -->
                    <circle cx="60" cy="72" r="10" fill="rgba(16,185,129,0.15)" stroke="#10b981" stroke-width="1.5"/>
                    <path d="M60 78V68M55 71l5-5 5 5" stroke="#10b981" stroke-width="1.5" stroke-linecap="round" stroke-linejoin="round"/>
                  </svg>
                </div>
                <div class="upload-text">
                  <p class="upload-cta">
                    <span class="cta-highlight">点击上传</span>或拖拽图片到此处
                  </p>
                  <p class="upload-hint">系统将自动识别病虫害类型</p>
                </div>
                <div class="upload-chips">
                  <span class="chip">JPG</span>
                  <span class="chip">PNG</span>
                  <span class="chip">WebP</span>
                </div>
              </div>

              <!-- 预览状态 -->
              <div v-else key="preview" class="upload-preview">
                <div class="preview-image-wrap">
                  <el-image :src="previewUrl" fit="contain" class="preview-img" :preview-src-list="[previewUrl]" zoom-rate="1.2" />
                  <div class="preview-overlay">
                    <button class="preview-action-btn" @click.stop="$refs.uploadInput.click()" title="更换图片">
                      <svg viewBox="0 0 20 20" fill="currentColor">
                        <path d="M4.5 3A1.5 1.5 0 003 4.5v11A1.5 1.5 0 004.5 17h11a1.5 1.5 0 001.5-1.5v-9A1.5 1.5 0 0015.5 5h-4.086a1.5 1.5 0 00-1.06.44L7.5 8.293A1.5 1.5 0 006.914 9.5H4.5zM14.5 4l3 3L6 18H4.5v-1.5L15.5 5.5 14.5 4z"/>
                      </svg>
                    </button>
                    <button class="preview-action-btn preview-remove" @click.stop="clearImage" title="移除图片">
                      <svg viewBox="0 0 20 20" fill="currentColor">
                        <path fill-rule="evenodd" d="M4.293 4.293a1 1 0 011.414 0L10 8.586l4.293-4.293a1 1 0 111.414 1.414L11.414 10l4.293 4.293a1 1 0 01-1.414 1.414L10 11.414l-4.293 4.293a1 1 0 01-1.414-1.414L8.586 10 4.293 5.707a1 1 0 010-1.414z" clip-rule="evenodd"/>
                      </svg>
                    </button>
                  </div>
                </div>
                <p class="preview-filename">{{ selectedFile?.name }}</p>
              </div>
            </transition>
          </div>

          <!-- 操作按钮 -->
          <div class="action-row">
            <el-button
              class="btn-detect"
              :class="{ 'btn-detect-ready': !!selectedFile && !detecting }"
              :loading="detecting"
              :disabled="!selectedFile"
              @click="handleDetect"
            >
              <span v-if="!detecting" class="btn-inner">
                <svg viewBox="0 0 20 20" fill="currentColor" width="18" height="18">
                  <path fill-rule="evenodd" d="M4 2a1 1 0 011 1v2.101a7.002 7.002 0 0111.601 2.566 1 1 0 11-1.885.666A5.002 5.002 0 005.999 7H9a1 1 0 010 2H4a1 1 0 01-1-1V3a1 1 0 011-1zm.008 9.057a1 1 0 011.276.61A5.002 5.002 0 0014.001 13H11a1 1 0 110-2h5a1 1 0 011 1v5a1 1 0 11-2 0v-2.101a7.002 7.002 0 01-11.601-2.566 1 1 0 01.61-1.276z" clip-rule="evenodd"/>
                </svg>
                {{ detecting ? 'AI 识别中...' : '开始识别' }}
              </span>
              <span v-else class="btn-inner">AI 正在分析图像...</span>
            </el-button>
            <el-button class="btn-reset" :disabled="detecting || (!selectedFile && !detectResult)" @click="clearAll">
              <svg viewBox="0 0 20 20" fill="currentColor" width="16" height="16">
                <path fill-rule="evenodd" d="M4 2a1 1 0 011 1v2.101a7.002 7.002 0 0111.601 2.566 1 1 0 11-1.885.666A5.002 5.002 0 005.999 7H9a1 1 0 010 2H4a1 1 0 01-1-1V3a1 1 0 011-1zm.008 9.057a1 1 0 011.276.61A5.002 5.002 0 0014.001 13H11a1 1 0 110-2h5a1 1 0 011 1v5a1 1 0 11-2 0v-2.101a7.002 7.002 0 01-11.601-2.566 1 1 0 01.61-1.276z" clip-rule="evenodd"/>
              </svg>
              重置
            </el-button>
          </div>
        </div>

        <!-- 识别说明 -->
        <div class="glass-card tips-card">
          <div class="tips-header">
            <svg viewBox="0 0 20 20" fill="currentColor" width="16" height="16">
              <path fill-rule="evenodd" d="M18 10a8 8 0 11-16 0 8 8 0 0116 0zm-7-4a1 1 0 11-2 0 1 1 0 012 0zM9 9a1 1 0 000 2v3a1 1 0 001 1h1a1 1 0 100-2v-3a1 1 0 00-1-1H9z" clip-rule="evenodd"/>
            </svg>
            识别技巧
          </div>
          <div class="tips-list">
            <div class="tip-item">
              <span class="tip-dot"></span>
              <span>尽量拍摄清晰的叶片正面照片</span>
            </div>
            <div class="tip-item">
              <span class="tip-dot"></span>
              <span>确保病虫害区域在画面中心位置</span>
            </div>
            <div class="tip-item">
              <span class="tip-dot"></span>
              <span>光线充足时拍摄效果更佳</span>
            </div>
            <div class="tip-item">
              <span class="tip-dot"></span>
              <span>单张图片仅包含一种作物叶片</span>
            </div>
          </div>
          <div class="tips-crops">
            <span class="crops-label">支持作物：</span>
            <span v-for="crop in supportedCrops" :key="crop" class="crop-tag">{{ crop }}</span>
          </div>
        </div>
      </div>

      <!-- 右侧：结果面板 -->
      <div class="right-column">
        <!-- 空状态 -->
        <transition name="slide-up" mode="out-in">
          <div v-if="!detectResult && !detecting" key="empty" class="glass-card result-empty-state">
            <div class="empty-animation">
              <div class="scan-line"></div>
              <svg viewBox="0 0 140 140" fill="none" class="empty-svg">
                <!-- 外圈 -->
                <circle cx="70" cy="70" r="65" stroke="#e2e8f0" stroke-width="1.5" stroke-dasharray="6 4"/>
                <!-- 扫描框 -->
                <rect x="25" y="25" width="90" height="90" rx="12" stroke="#cbd5e1" stroke-width="1.5" stroke-dasharray="8 4"/>
                <!-- 中心图标 -->
                <circle cx="70" cy="70" r="24" fill="rgba(16,185,129,0.06)" stroke="#10b981" stroke-width="1.5"/>
                <path d="M70 55C70 55 58 63 58 73C58 79.627 63.373 85 70 85C76.627 85 82 79.627 82 73C82 63 70 55 70 55Z" fill="rgba(16,185,129,0.15)" stroke="#10b981" stroke-width="1.5"/>
                <!-- 四角装饰 -->
                <path d="M20 40V25H35" stroke="#10b981" stroke-width="2" stroke-linecap="round"/>
                <path d="M105 40V25H120" stroke="#10b981" stroke-width="2" stroke-linecap="round"/>
                <path d="M20 100V115H35" stroke="#10b981" stroke-width="2" stroke-linecap="round"/>
                <path d="M105 100V115H120" stroke="#10b981" stroke-width="2" stroke-linecap="round"/>
              </svg>
              <div class="scan-dot"></div>
            </div>
            <h3 class="empty-title">等待上传图片</h3>
            <p class="empty-desc">上传农作物叶片图片，AI 将自动识别病虫害并提供防治建议</p>
            <div class="empty-steps">
              <div class="step-item">
                <div class="step-icon">1</div>
                <span>上传图片</span>
              </div>
              <div class="step-arrow">
                <svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2">
                  <path d="M5 12h14m-7-7l7 7-7 7"/>
                </svg>
              </div>
              <div class="step-item">
                <div class="step-icon">2</div>
                <span>AI 分析</span>
              </div>
              <div class="step-arrow">
                <svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2">
                  <path d="M5 12h14m-7-7l7 7-7 7"/>
                </svg>
              </div>
              <div class="step-item">
                <div class="step-icon">3</div>
                <span>获取结果</span>
              </div>
            </div>
          </div>

          <!-- 加载中 -->
          <div v-else-if="detecting" key="loading" class="glass-card result-loading-state">
            <div class="loading-animation">
              <div class="ai-brain">
                <svg viewBox="0 0 100 100" fill="none" class="brain-svg">
                  <circle cx="50" cy="50" r="45" stroke="rgba(16,185,129,0.12)" stroke-width="2"/>
                  <circle cx="50" cy="50" r="35" stroke="rgba(16,185,129,0.2)" stroke-width="1.5" stroke-dasharray="4 3"/>
                  <!-- 神经网络节点 -->
                  <circle cx="50" cy="30" r="4" fill="#10b981" class="node node-1"/>
                  <circle cx="30" cy="45" r="4" fill="#10b981" class="node node-2"/>
                  <circle cx="70" cy="45" r="4" fill="#10b981" class="node node-3"/>
                  <circle cx="38" cy="65" r="4" fill="#10b981" class="node node-4"/>
                  <circle cx="62" cy="65" r="4" fill="#10b981" class="node node-5"/>
                  <circle cx="50" cy="78" r="4" fill="#10b981" class="node node-6"/>
                  <!-- 连接线 -->
                  <line x1="50" y1="34" x2="30" y2="41" stroke="#10b981" stroke-width="1.5" opacity="0.5"/>
                  <line x1="50" y1="34" x2="70" y2="41" stroke="#10b981" stroke-width="1.5" opacity="0.5"/>
                  <line x1="34" y1="46" x2="38" y2="61" stroke="#10b981" stroke-width="1.5" opacity="0.4"/>
                  <line x1="66" y1="46" x2="62" y2="61" stroke="#10b981" stroke-width="1.5" opacity="0.4"/>
                  <line x1="30" y1="49" x2="50" y2="74" stroke="#10b981" stroke-width="1.5" opacity="0.3"/>
                  <line x1="70" y1="49" x2="50" y2="74" stroke="#10b981" stroke-width="1.5" opacity="0.3"/>
                  <line x1="42" y1="66" x2="50" y2="74" stroke="#10b981" stroke-width="1.5" opacity="0.4"/>
                  <line x1="58" y1="66" x2="50" y2="74" stroke="#10b981" stroke-width="1.5" opacity="0.4"/>
                </svg>
              </div>
              <div class="loading-orbs">
                <div class="orb orb-1"></div>
                <div class="orb orb-2"></div>
                <div class="orb orb-3"></div>
              </div>
            </div>
            <p class="loading-main">AI 正在分析图像</p>
            <p class="loading-sub">正在识别病虫害类型与严重程度...</p>
            <div class="loading-dots">
              <span></span><span></span><span></span>
            </div>
          </div>

          <!-- 检测结果 -->
          <div v-else-if="detectResult" key="result" class="glass-card result-card">
            <!-- 作物横幅 -->
            <div class="crop-hero" :class="getCropGradient(detectResult.crop_name)">
              <div class="crop-hero-content">
                <div class="crop-hero-left">
                  <span class="crop-hero-label">识别作物</span>
                  <span class="crop-hero-name">{{ detectResult.crop_name }}</span>
                  <span class="crop-hero-disease">确诊：{{ detectResult.disease_name }}</span>
                </div>
                <div class="crop-hero-icon">
                  <svg viewBox="0 0 64 64" fill="none">
                    <path d="M32 6C32 6 10 18 10 36C10 48.15 19.85 57 32 57C44.15 57 54 48.15 54 36C54 18 32 6 32 6Z" fill="rgba(255,255,255,0.2)" stroke="rgba(255,255,255,0.5)" stroke-width="1.5"/>
                    <path d="M32 18C32 18 16 28 16 40C16 46.627 23.373 52 32 52C40.627 52 48 46.627 48 40C48 28 32 18 32 18Z" fill="rgba(255,255,255,0.3)" stroke="rgba(255,255,255,0.7)" stroke-width="1.5"/>
                    <circle cx="32" cy="38" r="6" fill="white"/>
                    <path d="M32 20C32 20 22 28 22 38C22 41.314 26.686 44 32 44C37.314 44 42 41.314 42 38C42 28 32 20 32 20Z" fill="rgba(255,255,255,0.25)"/>
                  </svg>
                </div>
              </div>
            </div>

            <!-- 核心数据区 -->
            <div class="core-data">
              <!-- 严重程度 -->
              <div class="core-item sev-section">
                <div class="core-header">
                  <span class="core-label">严重程度</span>
                </div>
                <div class="sev-badge-large" :class="getSevClass(detectResult.severity)">
                  <span class="sev-icon">
                    <svg v-if="detectResult.severity === '轻度'" viewBox="0 0 20 20" fill="currentColor">
                      <path fill-rule="evenodd" d="M3 6a3 3 0 013-3h10a1 1 0 01.8 1.6L14.25 8l2.55 3.4A1 1 0 0116 13H6a1 1 0 00-1 1v3a1 1 0 11-2 0V6z" clip-rule="evenodd"/>
                    </svg>
                    <svg v-else-if="detectResult.severity === '中度'" viewBox="0 0 20 20" fill="currentColor">
                      <path fill-rule="evenodd" d="M8.257 3.099c.765-1.36 2.722-1.36 3.486 0l5.58 9.92c.75 1.334-.213 2.98-1.742 2.98H4.42c-1.53 0-2.493-1.646-1.743-2.98l5.58-9.92zM11 13a1 1 0 11-2 0 1 1 0 012 0zm-1-8a1 1 0 00-1 1v3a1 1 0 002 0V6a1 1 0 00-1-1z" clip-rule="evenodd"/>
                    </svg>
                    <svg v-else viewBox="0 0 20 20" fill="currentColor">
                      <path fill-rule="evenodd" d="M8.257 3.099c.765-1.36 2.722-1.36 3.486 0l5.58 9.92c.75 1.334-.213 2.98-1.742 2.98H4.42c-1.53 0-2.493-1.646-1.743-2.98l5.58-9.92zM11 13a1 1 0 11-2 0 1 1 0 012 0zm-1-8a1 1 0 00-1 1v3a1 1 0 002 0V6a1 1 0 00-1-1z" clip-rule="evenodd"/>
                    </svg>
                  </span>
                  <span class="sev-text">{{ detectResult.severity }}</span>
                </div>
                <p class="sev-desc">{{ getSevDesc(detectResult.severity) }}</p>
              </div>

              <!-- 置信度 -->
              <div class="core-item conf-section">
                <div class="core-header">
                  <span class="core-label">置信度</span>
                </div>
                <div class="conf-ring-wrap">
                  <svg class="conf-ring" viewBox="0 0 80 80">
                    <circle class="ring-bg" cx="40" cy="40" r="32" stroke-width="6"/>
                    <circle
                      class="ring-fill"
                      cx="40" cy="40" r="32"
                      stroke-width="6"
                      :stroke="getConfColor(detectResult.confidence)"
                      :stroke-dasharray="`${(detectResult.confidence / 100) * 201} 201`"
                      transform="rotate(-90 40 40)"
                    />
                  </svg>
                  <div class="conf-ring-text">
                    <span class="conf-num" :style="{ color: getConfColor(detectResult.confidence) }">{{ detectResult.confidence }}</span>
                    <span class="conf-unit">%</span>
                  </div>
                </div>
                <p class="conf-level">{{ getConfLevel(detectResult.confidence) }}</p>
              </div>
            </div>

            <!-- 防治建议 -->
            <div class="suggestion-section">
              <div class="suggestion-header">
                <svg viewBox="0 0 20 20" fill="currentColor" width="16" height="16">
                  <path fill-rule="evenodd" d="M18 10a8 8 0 11-16 0 8 8 0 0116 0zm-7-4a1 1 0 11-2 0 1 1 0 012 0zM9 9a1 1 0 000 2v3a1 1 0 001 1h1a1 1 0 100-2v-3a1 1 0 00-1-1H9z" clip-rule="evenodd"/>
                </svg>
                <span>防治建议</span>
              </div>
              <p class="suggestion-text">{{ detectResult.suggestion }}</p>
            </div>

            <!-- 操作区 -->
            <div class="result-actions">
              <el-button class="btn-feedback" type="primary" @click="handleFeedback">
                <svg viewBox="0 0 20 20" fill="currentColor" width="16" height="16">
                  <path fill-rule="evenodd" d="M18 10c0 3.866-3.582 7-8 7a8.841 8.841 0 01-4.083-.98L2 17l1.338-3.123C2.493 12.767 2 11.434 2 10c0-3.866 3.582-7 8-7s8 3.134 8 7zM7 9H5v2h2V9zm8 0h-2v2h2V9zM9 9h2v2H9V9z" clip-rule="evenodd"/>
                </svg>
                反馈纠错
              </el-button>
              <el-button class="btn-continue" @click="handleNewDetect">
                <svg viewBox="0 0 20 20" fill="currentColor" width="16" height="16">
                  <path fill-rule="evenodd" d="M4 2a1 1 0 011 1v2.101a7.002 7.002 0 0111.601 2.566 1 1 0 11-1.885.666A5.002 5.002 0 005.999 7H9a1 1 0 010 2H4a1 1 0 01-1-1V3a1 1 0 011-1zm.008 9.057a1 1 0 011.276.61A5.002 5.002 0 0014.001 13H11a1 1 0 110-2h5a1 1 0 011 1v5a1 1 0 11-2 0v-2.101a7.002 7.002 0 01-11.601-2.566 1 1 0 01.61-1.276z" clip-rule="evenodd"/>
                </svg>
                继续识别
              </el-button>
            </div>
          </div>
        </transition>
      </div>
    </div>

    <!-- 反馈对话框 -->
    <el-dialog
      v-model="feedbackDialogVisible"
      title="反馈纠错"
      width="520px"
      :close-on-click-modal="false"
      class="feedback-dialog"
    >
      <div class="feedback-header">
        <div class="feedback-icon">
          <svg viewBox="0 0 24 24" fill="none">
            <circle cx="12" cy="12" r="10" fill="rgba(16,185,129,0.1)" stroke="#10b981" stroke-width="1.5"/>
            <path d="M12 7v5m0 3h.01" stroke="#10b981" stroke-width="2" stroke-linecap="round"/>
          </svg>
        </div>
        <div>
          <p class="feedback-title">识别结果纠错</p>
          <p class="feedback-desc">感谢您帮助我们提高识别准确率</p>
        </div>
      </div>
      <el-form :model="feedbackForm" label-position="top" class="feedback-form">
        <el-form-item label="AI 预测结果">
          <el-input v-model="feedbackForm.predicted_result" disabled placeholder="预测结果" />
        </el-form-item>
        <el-form-item label="正确病害名称" required>
          <el-input v-model="feedbackForm.correct_result" placeholder="请输入正确的病害名称" clearable />
        </el-form-item>
        <el-form-item label="补充说明">
          <el-input v-model="feedbackForm.feedback_content" type="textarea" :rows="4" placeholder="可选：请详细描述您的意见或建议，帮助我们改进模型" />
        </el-form-item>
      </el-form>
      <template #footer>
        <el-button @click="feedbackDialogVisible = false">取消</el-button>
        <el-button type="primary" class="btn-submit-feedback" @click="submitFeedback">提交反馈</el-button>
      </template>
    </el-dialog>
  </div>
</template>

<script setup lang="ts">
import { ref, reactive } from 'vue'
import { ElMessage } from 'element-plus'
import { detectApi, type DetectResult } from '@/api/disease'
import { feedbackApi } from '@/api/feedback'

const uploadInput = ref<HTMLInputElement>()
const selectedFile = ref<File | null>(null)
const previewUrl = ref<string>('')
const detecting = ref(false)
const detectResult = ref<DetectResult | null>(null)
const isDragOver = ref(false)
const feedbackDialogVisible = ref(false)

const feedbackForm = reactive({
  predicted_result: '',
  correct_result: '',
  feedback_content: '',
  record_id: 0,
})

const supportedCrops = [
  '番茄', '黄瓜', '水稻', '小麦', '玉米', '苹果', '葡萄', '棉花', '柑橘', '大豆',
]

function handleDrop(e: DragEvent) {
  isDragOver.value = false
  const file = e.dataTransfer?.files?.[0]
  if (file) processFile(file)
}

function handleFileInput(e: Event) {
  const file = (e.target as HTMLInputElement).files?.[0]
  if (file) processFile(file)
}

function processFile(file: File) {
  if (!file.type.startsWith('image/')) { ElMessage.error('请上传图片文件'); return }
  if (file.size > 10 * 1024 * 1024) { ElMessage.error('图片大小不能超过 10MB'); return }
  selectedFile.value = file
  previewUrl.value = URL.createObjectURL(file)
}

function clearImage() {
  selectedFile.value = null
  previewUrl.value = ''
  if (uploadInput.value) uploadInput.value.value = ''
}

function clearAll() {
  clearImage()
  detectResult.value = null
}

async function handleDetect() {
  if (!selectedFile.value) { ElMessage.warning('请先上传图片'); return }
  detecting.value = true
  detectResult.value = null
  try {
    const res = await detectApi.upload(selectedFile.value)
    detectResult.value = res
    feedbackForm.record_id = 0
    feedbackForm.predicted_result = res.disease_name
    ElMessage.success('识别完成！')
  } catch { ElMessage.error('识别失败，请重试') }
  finally { detecting.value = false }
}

function handleFeedback() {
  if (!detectResult.value) return
  feedbackForm.predicted_result = detectResult.value.disease_name
  feedbackForm.correct_result = ''
  feedbackForm.feedback_content = ''
  feedbackDialogVisible.value = true
}

async function submitFeedback() {
  if (!feedbackForm.correct_result) { ElMessage.warning('请输入正确的病害名称'); return }
  try {
    await feedbackApi.submit({
      record_id: feedbackForm.record_id,
      predicted_result: feedbackForm.predicted_result,
      correct_result: feedbackForm.correct_result,
      feedback_content: feedbackForm.feedback_content,
    })
    ElMessage.success('反馈提交成功，感谢您的帮助！')
    feedbackDialogVisible.value = false
  } catch { ElMessage.error('反馈提交失败') }
}

function handleNewDetect() { clearAll() }

function getSevClass(s: string) {
  if (s === '重度') return 'sev-high'
  if (s === '中度') return 'sev-mid'
  return 'sev-low'
}

function getSevDesc(s: string) {
  if (s === '重度') return '病情严重，建议立即采取防治措施'
  if (s === '中度') return '已有明显症状，需密切关注并及时处理'
  return '症状轻微，发现及时，请注意观察'
}

function getConfColor(v: number) {
  if (v >= 85) return '#ef4444'
  if (v >= 70) return '#f59e0b'
  return '#10b981'
}

function getConfLevel(v: number) {
  if (v >= 85) return '高度可信'
  if (v >= 70) return '中度可信'
  return '可信'
}

function getCropGradient(crop: string) {
  const map: Record<string, string> = {
    '番茄': 'grad-tomato',
    '黄瓜': 'grad-cucumber',
    '水稻': 'grad-rice',
    '小麦': 'grad-wheat',
    '玉米': 'grad-corn',
    '苹果': 'grad-apple',
    '葡萄': 'grad-grape',
    '棉花': 'grad-cotton',
    '柑橘': 'grad-citrus',
    '大豆': 'grad-soybean',
  }
  return map[crop] || 'grad-default'
}
</script>

<style scoped>
/* ===== 页面基础 ===== */
.detect-page {
  display: flex;
  flex-direction: column;
  gap: 24px;
  padding-bottom: 32px;
}

/* ===== Hero 区域 ===== */
.hero-section {
  position: relative;
  border-radius: 20px;
  overflow: hidden;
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
  padding: 28px 32px;
  display: flex;
  align-items: center;
  gap: 24px;
}
.hero-icon {
  flex-shrink: 0;
  width: 64px;
  height: 64px;
}
.hero-icon svg { width: 100%; height: 100%; }
.hero-text { flex: 1; }
.hero-title {
  font-size: 24px;
  font-weight: 800;
  color: white;
  margin: 0 0 6px;
  letter-spacing: -0.3px;
}
.hero-sub {
  font-size: 14px;
  color: rgba(255,255,255,0.7);
  margin: 0;
  line-height: 1.6;
}
.hero-stats {
  display: flex;
  align-items: center;
  gap: 0;
  background: rgba(255,255,255,0.1);
  border-radius: 12px;
  padding: 12px 20px;
  border: 1px solid rgba(255,255,255,0.15);
}
.stat-item {
  display: flex;
  flex-direction: column;
  align-items: center;
  padding: 0 16px;
}
.stat-num {
  font-size: 22px;
  font-weight: 800;
  color: white;
  line-height: 1;
}
.stat-label {
  font-size: 11px;
  color: rgba(255,255,255,0.6);
  margin-top: 3px;
}
.stat-divider {
  width: 1px;
  height: 32px;
  background: rgba(255,255,255,0.2);
}

/* ===== 主内容区 ===== */
.main-content {
  display: flex;
  gap: 20px;
  align-items: stretch;
}

/* ===== 玻璃卡片 ===== */
.glass-card {
  background: white;
  border-radius: 20px;
  border: 1px solid rgba(241,245,249,0.8);
  box-shadow:
    0 1px 3px rgba(0,0,0,0.04),
    0 4px 16px rgba(0,0,0,0.04);
  transition: box-shadow 0.3s;
}
.glass-card:hover {
  box-shadow:
    0 4px 8px rgba(0,0,0,0.04),
    0 12px 32px rgba(0,0,0,0.08);
}

/* ===== 左侧列 ===== */
.left-column {
  display: flex;
  flex-direction: column;
  align-items: stretch;
  flex: 1 1 0;
  min-width: 0;
}

.left-column > .upload-card { flex: 1; }
.left-column > .tips-card { flex: 1; }

/* ===== 上传卡片 ===== */
.upload-card { padding: 24px; display: flex; flex-direction: column; }

.card-title-row {
  display: flex;
  align-items: center;
  gap: 12px;
  margin-bottom: 20px;
}
.card-icon {
  width: 40px;
  height: 40px;
  background: linear-gradient(135deg, rgba(16,185,129,0.1), rgba(5,150,105,0.15));
  border-radius: 10px;
  display: flex;
  align-items: center;
  justify-content: center;
  color: #10b981;
  flex-shrink: 0;
}
.card-icon svg { width: 20px; height: 20px; }
.card-title {
  font-size: 16px;
  font-weight: 700;
  color: #0f172a;
  margin: 0 0 2px;
}
.card-subtitle {
  font-size: 12px;
  color: #94a3b8;
  margin: 0;
}

/* ===== 上传区域 ===== */
.upload-zone {
  border: 2px dashed #e2e8f0;
  border-radius: 16px;
  transition: all 0.25s;
  cursor: pointer;
  min-height: 200px;
  display: flex;
  align-items: center;
  justify-content: center;
  position: relative;
  overflow: hidden;
  background: #fafafa;
  flex: 1;
}
.upload-zone:hover { border-color: #10b981; background: rgba(16,185,129,0.03); }
.upload-zone.drag-over {
  border-color: #10b981;
  background: rgba(16,185,129,0.06);
  transform: scale(1.01);
}
.upload-zone.has-image { cursor: default; background: transparent; border-style: solid; border-color: #e2e8f0; }

.upload-idle {
  padding: 32px 24px;
  text-align: center;
  width: 100%;
}
.upload-graphic {
  width: 120px;
  height: 100px;
  margin: 0 auto 16px;
}
.upload-graphic svg { width: 100%; height: 100%; }
.upload-text { margin-bottom: 16px; }
.upload-cta {
  font-size: 15px;
  color: #475569;
  margin: 0 0 6px;
}
.cta-highlight {
  color: #10b981;
  font-weight: 700;
}
.upload-hint {
  font-size: 13px;
  color: #94a3b8;
  margin: 0;
}
.upload-chips {
  display: flex;
  justify-content: center;
  gap: 8px;
}
.chip {
  font-size: 11px;
  font-weight: 600;
  padding: 3px 10px;
  border-radius: 20px;
  background: rgba(16,185,129,0.08);
  color: #059669;
  letter-spacing: 0.5px;
}

/* 预览 */
.upload-preview { padding: 16px; width: 100%; text-align: center; }
.preview-image-wrap {
  position: relative;
  border-radius: 12px;
  overflow: hidden;
  background: #f8fafc;
}
.preview-img { width: 100%; height: 260px; display: block; border-radius: 12px; }
.preview-overlay {
  position: absolute;
  inset: 0;
  background: rgba(0,0,0,0.4);
  display: flex;
  align-items: center;
  justify-content: center;
  gap: 12px;
  opacity: 0;
  transition: opacity 0.2s;
  border-radius: 12px;
}
.preview-image-wrap:hover .preview-overlay { opacity: 1; }
.preview-action-btn {
  width: 38px;
  height: 38px;
  border-radius: 50%;
  border: 2px solid white;
  background: rgba(255,255,255,0.15);
  color: white;
  cursor: pointer;
  display: flex;
  align-items: center;
  justify-content: center;
  transition: all 0.2s;
  backdrop-filter: blur(4px);
}
.preview-action-btn svg { width: 18px; height: 18px; }
.preview-action-btn:hover { background: rgba(255,255,255,0.3); transform: scale(1.1); }
.preview-action-btn.preview-remove:hover { background: rgba(239,68,68,0.7); border-color: #ef4444; }
.preview-filename {
  font-size: 12px;
  color: #94a3b8;
  margin: 8px 0 0;
  overflow: hidden;
  text-overflow: ellipsis;
  white-space: nowrap;
}

/* ===== 操作按钮 ===== */
.action-row {
  display: flex;
  gap: 12px;
  margin-top: 16px;
}
.btn-detect {
  flex: 1;
  height: 50px;
  border-radius: 14px;
  font-size: 15px;
  font-weight: 700;
  background: linear-gradient(135deg, #e2e8f0, #cbd5e1) !important;
  border: none !important;
  color: #94a3b8 !important;
  transition: all 0.3s;
  overflow: hidden;
  position: relative;
}
.btn-detect.btn-detect-ready {
  background: linear-gradient(135deg, #10b981, #059669) !important;
  color: white !important;
  box-shadow: 0 4px 16px rgba(16,185,129,0.35);
}
.btn-detect.btn-detect-ready:hover {
  transform: translateY(-2px);
  box-shadow: 0 8px 24px rgba(16,185,129,0.4);
}
.btn-inner {
  display: flex;
  align-items: center;
  justify-content: center;
  gap: 8px;
}
.btn-reset {
  height: 50px;
  border-radius: 14px;
  font-size: 14px;
  font-weight: 600;
  border: 1.5px solid #e2e8f0 !important;
  color: #64748b !important;
  background: transparent !important;
  display: flex;
  align-items: center;
  justify-content: center;
  gap: 6px;
  transition: all 0.2s;
}
.btn-reset:hover { border-color: #10b981 !important; color: #10b981 !important; }

/* ===== 识别技巧卡片 ===== */
.tips-card { padding: 20px 24px; display: flex; flex-direction: column; }
.tips-header {
  display: flex;
  align-items: center;
  gap: 8px;
  font-size: 14px;
  font-weight: 700;
  color: #0f172a;
  margin-bottom: 14px;
  color: #059669;
}
.tips-header svg { color: #10b981; }
.tips-list {
  display: flex;
  flex-direction: column;
  gap: 10px;
  margin-bottom: 14px;
  flex: 1;
}
.tip-item {
  display: flex;
  align-items: center;
  gap: 10px;
  font-size: 13px;
  color: #475569;
}
.tip-dot {
  width: 6px;
  height: 6px;
  border-radius: 50%;
  background: #10b981;
  flex-shrink: 0;
}
.tips-crops {
  display: flex;
  align-items: center;
  flex-wrap: wrap;
  gap: 6px;
  border-top: 1px solid #f1f5f9;
  padding-top: 12px;
}
.crops-label { font-size: 12px; color: #94a3b8; font-weight: 600; }
.crop-tag {
  font-size: 11px;
  padding: 3px 10px;
  border-radius: 20px;
  background: #f0fdf4;
  color: #059669;
  border: 1px solid rgba(16,185,129,0.15);
}

/* ===== 右侧列 ===== */
.right-column {
  display: flex;
  flex-direction: column;
  align-items: stretch;
  flex: 1;
  min-width: 0;
}
.right-column > .glass-card { flex: 1; }
.result-empty-state, .result-loading-state {
  padding: 40px 32px;
  display: flex;
  flex-direction: column;
  align-items: center;
  justify-content: center;
  text-align: center;
  min-height: 300px;
}

/* 空状态动画 */
.empty-animation {
  position: relative;
  width: 140px;
  height: 140px;
  margin-bottom: 24px;
  flex-shrink: 0;
}
.empty-svg { width: 100%; height: 100%; }
.scan-line {
  position: absolute;
  left: 25px;
  right: 25px;
  height: 2px;
  background: linear-gradient(90deg, transparent, #10b981, transparent);
  animation: scanMove 3s ease-in-out infinite;
  border-radius: 1px;
}
@keyframes scanMove {
  0%, 100% { top: 25px; opacity: 0; }
  10% { opacity: 1; }
  50% { top: 100px; opacity: 1; }
  60% { opacity: 0; }
}
.scan-dot {
  position: absolute;
  left: 50%;
  top: 50%;
  transform: translate(-50%, -50%);
  width: 8px;
  height: 8px;
  background: #10b981;
  border-radius: 50%;
  animation: pulse 2s ease-in-out infinite;
}
@keyframes pulse {
  0%, 100% { box-shadow: 0 0 0 0 rgba(16,185,129,0.4); }
  50% { box-shadow: 0 0 0 12px rgba(16,185,129,0); }
}
.empty-title { font-size: 18px; font-weight: 700; color: #0f172a; margin: 0 0 8px; flex-shrink: 0; }
.empty-desc { font-size: 14px; color: #94a3b8; margin: 0 0 24px; line-height: 1.6; max-width: 280px; flex-shrink: 0; }
.empty-steps {
  display: flex;
  align-items: center;
  gap: 8px;
  flex-shrink: 0;
}
.step-item {
  display: flex;
  flex-direction: column;
  align-items: center;
  gap: 4px;
}
.step-icon {
  width: 32px;
  height: 32px;
  border-radius: 50%;
  background: linear-gradient(135deg, #10b981, #059669);
  color: white;
  font-size: 13px;
  font-weight: 700;
  display: flex;
  align-items: center;
  justify-content: center;
}
.step-item span { font-size: 11px; color: #64748b; }
.step-arrow { color: #cbd5e1; }
.step-arrow svg { width: 16px; height: 16px; }

/* 加载动画 */
.loading-animation {
  position: relative;
  width: 120px;
  height: 120px;
  margin-bottom: 24px;
}
.ai-brain { position: relative; z-index: 2; }
.brain-svg { width: 100%; height: 100%; }
.node { animation: nodeFlash 1.5s ease-in-out infinite; }
.node-1 { animation-delay: 0s; }
.node-2 { animation-delay: 0.15s; }
.node-3 { animation-delay: 0.3s; }
.node-4 { animation-delay: 0.45s; }
.node-5 { animation-delay: 0.6s; }
.node-6 { animation-delay: 0.75s; }
@keyframes nodeFlash {
  0%, 100% { opacity: 0.4; transform: scale(1); }
  50% { opacity: 1; transform: scale(1.4); }
}
.loading-orbs { position: absolute; inset: 0; }
.orb {
  position: absolute;
  border-radius: 50%;
  animation: orbFloat 2s ease-in-out infinite;
}
.orb-1 {
  width: 12px;
  height: 12px;
  background: rgba(16,185,129,0.3);
  top: 0;
  left: 50%;
  animation-delay: 0s;
}
.orb-2 {
  width: 8px;
  height: 8px;
  background: rgba(16,185,129,0.2);
  bottom: 10px;
  right: 10px;
  animation-delay: 0.5s;
}
.orb-3 {
  width: 10px;
  height: 10px;
  background: rgba(16,185,129,0.25);
  bottom: 5px;
  left: 15px;
  animation-delay: 1s;
}
@keyframes orbFloat {
  0%, 100% { transform: translateY(0) scale(1); opacity: 0.5; }
  50% { transform: translateY(-10px) scale(1.3); opacity: 1; }
}
.loading-main { font-size: 18px; font-weight: 700; color: #0f172a; margin: 0 0 6px; }
.loading-sub { font-size: 13px; color: #94a3b8; margin: 0 0 16px; }
.loading-dots {
  display: flex;
  gap: 6px;
}
.loading-dots span {
  width: 6px;
  height: 6px;
  background: #10b981;
  border-radius: 50%;
  animation: dotBounce 1.4s ease-in-out infinite;
}
.loading-dots span:nth-child(2) { animation-delay: 0.2s; }
.loading-dots span:nth-child(3) { animation-delay: 0.4s; }
@keyframes dotBounce {
  0%, 80%, 100% { transform: scale(0.6); opacity: 0.4; }
  40% { transform: scale(1); opacity: 1; }
}

/* ===== 结果卡片 ===== */
.result-card {
  padding: 0;
  overflow: hidden;
  display: flex;
  flex-direction: column;
}

/* 作物横幅 */
.crop-hero {
  padding: 20px 24px;
  color: white;
  position: relative;
  overflow: hidden;
}
.crop-hero::before {
  content: '';
  position: absolute;
  top: -30px;
  right: -30px;
  width: 120px;
  height: 120px;
  border-radius: 50%;
  background: rgba(255,255,255,0.08);
}
.crop-hero::after {
  content: '';
  position: absolute;
  bottom: -40px;
  left: 20%;
  width: 80px;
  height: 80px;
  border-radius: 50%;
  background: rgba(255,255,255,0.05);
}
.grad-tomato { background: linear-gradient(135deg, #be123c, #e11d48, #fb7185); }
.grad-cucumber { background: linear-gradient(135deg, #15803d, #16a34a, #4ade80); }
.grad-rice { background: linear-gradient(135deg, #a16207, #ca8a04, #facc15); }
.grad-wheat { background: linear-gradient(135deg, #92400e, #b45309, #d97706); }
.grad-corn { background: linear-gradient(135deg, #b45309, #d97706, #fbbf24); }
.grad-apple { background: linear-gradient(135deg, #9f1239, #be123c, #f43f5e); }
.grad-grape { background: linear-gradient(135deg, #6d28d9, #7c3aed, #a78bfa); }
.grad-cotton { background: linear-gradient(135deg, #64748b, #94a3b8, #e2e8f0); }
.grad-citrus { background: linear-gradient(135deg, #b45309, #ea580c, #fb923c); }
.grad-soybean { background: linear-gradient(135deg, #65a30d, #84cc16, #a3e635); }
.grad-default { background: linear-gradient(135deg, #064e3b, #047857, #10b981); }
.crop-hero-content {
  position: relative;
  z-index: 1;
  display: flex;
  align-items: flex-start;
  justify-content: space-between;
}
.crop-hero-left { display: flex; flex-direction: column; }
.crop-hero-label { font-size: 11px; color: rgba(255,255,255,0.6); margin-bottom: 4px; text-transform: uppercase; letter-spacing: 0.5px; }
.crop-hero-name { font-size: 26px; font-weight: 800; color: white; line-height: 1.1; margin-bottom: 4px; }
.crop-hero-disease { font-size: 13px; color: rgba(255,255,255,0.8); font-weight: 500; }
.crop-hero-icon { width: 64px; height: 64px; flex-shrink: 0; }
.crop-hero-icon svg { width: 100%; height: 100%; }

/* 核心数据区 */
.core-data {
  display: grid;
  grid-template-columns: 1fr 1fr;
  gap: 12px;
  padding: 16px 20px;
}
.core-item { display: flex; flex-direction: column; align-items: center; }
.core-header { width: 100%; margin-bottom: 10px; }
.core-label {
  font-size: 12px;
  color: #94a3b8;
  font-weight: 600;
  text-transform: uppercase;
  letter-spacing: 0.5px;
}

/* 严重程度 */
.sev-badge-large {
  display: flex;
  align-items: center;
  gap: 6px;
  padding: 8px 18px;
  border-radius: 24px;
  font-size: 15px;
  font-weight: 700;
  margin-bottom: 6px;
}
.sev-badge-large.sev-low { background: rgba(16,185,129,0.1); color: #059669; }
.sev-badge-large.sev-mid { background: rgba(245,158,11,0.1); color: #d97706; }
.sev-badge-large.sev-high { background: rgba(239,68,68,0.1); color: #dc2626; }
.sev-icon { display: flex; align-items: center; }
.sev-icon svg { width: 18px; height: 18px; }
.sev-desc { font-size: 11px; color: #94a3b8; margin: 0; text-align: center; }

/* 置信度环形图 */
.conf-ring-wrap { position: relative; width: 80px; height: 80px; margin-bottom: 6px; }
.conf-ring { width: 80px; height: 80px; transform: rotate(-90deg); }
.ring-bg { fill: none; stroke: #f1f5f9; }
.ring-fill {
  fill: none;
  stroke-linecap: round;
  transition: stroke-dasharray 1.5s cubic-bezier(0.4, 0, 0.2, 1);
}
.conf-ring-text {
  position: absolute;
  inset: 0;
  display: flex;
  align-items: center;
  justify-content: center;
  transform: rotate(0);
}
.conf-num { font-size: 22px; font-weight: 800; line-height: 1; }
.conf-unit { font-size: 12px; font-weight: 600; color: #64748b; }
.conf-level { font-size: 12px; color: #64748b; margin: 0; font-weight: 500; }

/* 防治建议 */
.suggestion-section {
  margin: 0 20px;
  background: linear-gradient(135deg, rgba(245,158,11,0.06), rgba(217,119,6,0.04));
  border: 1px solid rgba(245,158,11,0.15);
  border-radius: 14px;
  padding: 14px 16px;
}
.suggestion-header {
  display: flex;
  align-items: center;
  gap: 6px;
  font-size: 13px;
  font-weight: 700;
  color: #92400e;
  margin-bottom: 8px;
}
.suggestion-text {
  font-size: 14px;
  color: #78350f;
  line-height: 1.8;
  margin: 0;
}

/* 操作区 */
.result-actions {
  display: flex;
  gap: 10px;
  padding: 16px 20px;
  margin-top: 4px;
}
.btn-feedback {
  flex: 1;
  height: 46px;
  border-radius: 12px;
  font-size: 14px;
  font-weight: 700;
  background: linear-gradient(135deg, #10b981, #059669) !important;
  border: none !important;
  color: white !important;
  box-shadow: 0 2px 8px rgba(16,185,129,0.25);
  display: flex;
  align-items: center;
  justify-content: center;
  gap: 6px;
  transition: all 0.2s;
}
.btn-feedback:hover { transform: translateY(-1px); box-shadow: 0 4px 14px rgba(16,185,129,0.35); }
.btn-continue {
  flex: 1;
  height: 46px;
  border-radius: 12px;
  font-size: 14px;
  font-weight: 600;
  border: 1.5px solid #e2e8f0 !important;
  color: #64748b !important;
  background: transparent !important;
  display: flex;
  align-items: center;
  justify-content: center;
  gap: 6px;
  transition: all 0.2s;
}
.btn-continue:hover { border-color: #10b981 !important; color: #10b981 !important; }

/* ===== 过渡动画 ===== */
.fade-enter-active, .fade-leave-active { transition: opacity 0.3s ease; }
.fade-enter-from, .fade-leave-to { opacity: 0; }
.slide-up-enter-active { transition: all 0.4s ease-out; }
.slide-up-leave-active { transition: all 0.3s ease-in; }
.slide-up-enter-from { opacity: 0; transform: translateY(16px); }
.slide-up-leave-to { opacity: 0; transform: translateY(-8px); }

/* ===== 反馈弹窗 ===== */
:deep(.feedback-dialog) .el-dialog {
  border-radius: 20px;
  overflow: hidden;
}
:deep(.feedback-dialog .el-dialog__header) {
  padding: 20px 24px 0;
  margin: 0;
}
:deep(.feedback-dialog .el-dialog__body) {
  padding: 16px 24px 24px;
}
:deep(.feedback-dialog .el-dialog__footer) {
  padding: 0 24px 20px;
  border-top: none;
}
.feedback-header {
  display: flex;
  align-items: center;
  gap: 12px;
  margin-bottom: 20px;
  padding-bottom: 16px;
  border-bottom: 1px solid #f1f5f9;
}
.feedback-icon { width: 44px; height: 44px; flex-shrink: 0; }
.feedback-icon svg { width: 100%; height: 100%; }
.feedback-title { font-size: 15px; font-weight: 700; color: #0f172a; margin: 0 0 3px; }
.feedback-desc { font-size: 13px; color: #94a3b8; margin: 0; }
.feedback-form :deep(.el-form-item__label) {
  font-size: 13px;
  font-weight: 600;
  color: #374151;
  padding-bottom: 6px;
}
.feedback-form :deep(.el-input__wrapper) {
  border-radius: 10px;
  box-shadow: none !important;
  border: 1.5px solid #e2e8f0;
  transition: border-color 0.2s;
}
.feedback-form :deep(.el-input__wrapper:hover),
.feedback-form :deep(.el-input__wrapper.is-focus) { border-color: #10b981; }
.feedback-form :deep(.el-textarea__inner) {
  border-radius: 10px;
  border: 1.5px solid #e2e8f0;
  box-shadow: none !important;
  resize: none;
  transition: border-color 0.2s;
  font-family: inherit;
}
.feedback-form :deep(.el-textarea__inner:focus) { border-color: #10b981; }
.btn-submit-feedback {
  background: linear-gradient(135deg, #10b981, #059669) !important;
  border: none !important;
  border-radius: 10px;
  font-weight: 600;
  color: white !important;
}
</style>
