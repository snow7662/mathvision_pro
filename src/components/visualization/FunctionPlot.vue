<template>
  <div class="p-6">
    <div class="mb-6">
      <h2 class="text-2xl font-bold text-gray-900 mb-2">函数绘图</h2>
      <p class="text-gray-600">绘制一元函数、参数方程、极坐标等数学函数图像</p>
    </div>

    <div class="grid grid-cols-1 lg:grid-cols-3 gap-6">
      <!-- 控制面板 -->
      <div class="lg:col-span-1 space-y-4">
        <!-- 函数输入 -->
        <div class="bg-gray-50 rounded-lg p-4">
          <label class="block text-sm font-medium text-gray-700 mb-2">函数表达式</label>
          <input
            v-model="functionExpression"
            @keyup.enter="plotFunction"
            type="text"
            placeholder="如: x^2, sin(x), exp(x)"
            class="w-full px-3 py-2 border border-gray-300 rounded-md focus:outline-none focus:ring-2 focus:ring-primary-500"
          />
          <div class="mt-2 text-xs text-gray-500">
            支持: +, -, *, /, ^, sin, cos, tan, exp, log, sqrt, abs
          </div>
        </div>

        <!-- 绘图范围 -->
        <div class="bg-gray-50 rounded-lg p-4">
          <label class="block text-sm font-medium text-gray-700 mb-3">绘图范围</label>
          <div class="grid grid-cols-2 gap-3">
            <div>
              <label class="block text-xs text-gray-600 mb-1">x 最小值</label>
              <input
                v-model.number="xMin"
                type="number"
                step="any"
                class="w-full px-2 py-1 text-sm border border-gray-300 rounded focus:outline-none focus:ring-1 focus:ring-primary-500"
              />
            </div>
            <div>
              <label class="block text-xs text-gray-600 mb-1">x 最大值</label>
              <input
                v-model.number="xMax"
                type="number"
                step="any"
                class="w-full px-2 py-1 text-sm border border-gray-300 rounded focus:outline-none focus:ring-1 focus:ring-primary-500"
              />
            </div>
            <div>
              <label class="block text-xs text-gray-600 mb-1">y 最小值</label>
              <input
                v-model.number="yMin"
                type="number"
                step="any"
                class="w-full px-2 py-1 text-sm border border-gray-300 rounded focus:outline-none focus:ring-1 focus:ring-primary-500"
              />
            </div>
            <div>
              <label class="block text-xs text-gray-600 mb-1">y 最大值</label>
              <input
                v-model.number="yMax"
                type="number"
                step="any"
                class="w-full px-2 py-1 text-sm border border-gray-300 rounded focus:outline-none focus:ring-1 focus:ring-primary-500"
              />
            </div>
          </div>
        </div>

        <!-- 绘图选项 -->
        <div class="bg-gray-50 rounded-lg p-4">
          <label class="block text-sm font-medium text-gray-700 mb-3">绘图选项</label>
          <div class="space-y-2">
            <label class="flex items-center">
              <input
                v-model="showGrid"
                type="checkbox"
                class="mr-2"
              />
              <span class="text-sm">显示网格</span>
            </label>
            <label class="flex items-center">
              <input
                v-model="showAxes"
                type="checkbox"
                class="mr-2"
              />
              <span class="text-sm">显示坐标轴</span>
            </label>
            <label class="flex items-center">
              <input
                v-model="showLabels"
                type="checkbox"
                class="mr-2"
              />
              <span class="text-sm">显示标签</span>
            </label>
          </div>
        </div>

        <!-- 绘图按钮 -->
        <button
          @click="plotFunction"
          :disabled="!functionExpression || loading"
          class="w-full bg-primary-600 text-white py-2 rounded-lg font-medium hover:bg-primary-700 disabled:bg-gray-400 transition-colors"
        >
          {{ loading ? '绘制中...' : '绘制函数' }}
        </button>

        <!-- 示例函数 -->
        <div class="bg-blue-50 rounded-lg p-4">
          <h3 class="text-sm font-medium text-gray-700 mb-2">示例函数</h3>
          <div class="space-y-1">
            <button
              v-for="example in examples"
              :key="example.expression"
              @click="loadExample(example)"
              class="block w-full text-left text-xs bg-white p-2 rounded border hover:bg-gray-50 transition-colors"
            >
              <div class="font-mono text-primary-600">{{ example.expression }}</div>
              <div class="text-gray-600">{{ example.description }}</div>
            </button>
          </div>
        </div>
      </div>

      <!-- 绘图区域 -->
      <div class="lg:col-span-2">
        <div class="bg-white rounded-lg shadow-sm border p-4">
          <div class="flex justify-between items-center mb-4">
            <h3 class="text-lg font-semibold text-gray-900">函数图像</h3>
            <div class="space-x-2">
              <button
                @click="resetZoom"
                class="text-xs bg-gray-500 text-white px-3 py-1 rounded hover:bg-gray-600 transition-colors"
              >
                重置缩放
              </button>
              <button
                @click="exportPlot"
                class="text-xs bg-green-500 text-white px-3 py-1 rounded hover:bg-green-600 transition-colors"
              >
                导出图像
              </button>
            </div>
          </div>
          
          <!-- SVG 绘图区域 -->
          <div class="plot-container bg-white border rounded" style="height: 500px;">
            <svg
              ref="plotSvg"
              width="100%"
              height="100%"
              viewBox="0 0 600 400"
              class="w-full h-full"
            >
              <!-- 网格 -->
              <defs>
                <pattern id="grid" width="20" height="20" patternUnits="userSpaceOnUse">
                  <path d="M 20 0 L 0 0 0 20" fill="none" stroke="#e5e7eb" stroke-width="0.5"/>
                </pattern>
              </defs>
              <rect v-if="showGrid" width="100%" height="100%" fill="url(#grid)" />
              
              <!-- 坐标轴 -->
              <g v-if="showAxes">
                <!-- X轴 -->
                <line :x1="0" :y1="yAxisPos" :x2="600" :y2="yAxisPos" stroke="#374151" stroke-width="1"/>
                <!-- Y轴 -->
                <line :x1="xAxisPos" :y1="0" :x2="xAxisPos" :y2="400" stroke="#374151" stroke-width="1"/>
              </g>
              
              <!-- 坐标轴标签 -->
              <g v-if="showLabels && showAxes">
                <!-- X轴标签 -->
                <g v-for="(tick, index) in xTicks" :key="'x-' + index">
                  <line :x1="tick.pos" :y1="yAxisPos - 3" :x2="tick.pos" :y2="yAxisPos + 3" stroke="#374151"/>
                  <text :x="tick.pos" :y="yAxisPos + 15" text-anchor="middle" class="text-xs fill-gray-600">
                    {{ tick.label }}
                  </text>
                </g>
                
                <!-- Y轴标签 -->
                <g v-for="(tick, index) in yTicks" :key="'y-' + index">
                  <line :x1="xAxisPos - 3" :y1="tick.pos" :x2="xAxisPos + 3" :y2="tick.pos" stroke="#374151"/>
                  <text :x="xAxisPos - 8" :y="tick.pos + 3" text-anchor="end" class="text-xs fill-gray-600">
                    {{ tick.label }}
                  </text>
                </g>
              </g>
              
              <!-- 函数曲线 -->
              <path
                v-if="functionPath"
                :d="functionPath"
                fill="none"
                stroke="#3b82f6"
                stroke-width="2"
                class="function-curve"
              />
              
              <!-- 错误提示 -->
              <text v-if="error" x="300" y="200" text-anchor="middle" class="text-sm fill-red-600">
                {{ error }}
              </text>
              
              <!-- 空状态 -->
              <text v-if="!functionPath && !error" x="300" y="200" text-anchor="middle" class="text-sm fill-gray-500">
                输入函数表达式并点击绘制
              </text>
            </svg>
          </div>
        </div>
      </div>
    </div>
  </div>
</template>

<script>
import { ref, computed, onMounted } from 'vue'

export default {
  name: 'FunctionPlot',
  setup() {
    const functionExpression = ref('x^2')
    const xMin = ref(-10)
    const xMax = ref(10)
    const yMin = ref(-10)
    const yMax = ref(10)
    const showGrid = ref(true)
    const showAxes = ref(true)
    const showLabels = ref(true)
    const loading = ref(false)
    const error = ref('')
    const functionPath = ref('')
    const plotSvg = ref(null)

    const examples = [
      { expression: 'x^2', description: '二次函数' },
      { expression: 'sin(x)', description: '正弦函数' },
      { expression: 'cos(x)', description: '余弦函数' },
      { expression: 'tan(x)', description: '正切函数' },
      { expression: 'exp(x)', description: '指数函数' },
      { expression: 'log(x)', description: '对数函数' },
      { expression: 'sqrt(x)', description: '平方根函数' },
      { expression: 'abs(x)', description: '绝对值函数' },
      { expression: 'x^3 - 3*x', description: '三次函数' },
      { expression: '1/x', description: '反比例函数' }
    ]

    // 计算坐标轴位置
    const xAxisPos = computed(() => {
      const yRange = yMax.value - yMin.value
      const yZero = -yMin.value / yRange
      return Math.max(0, Math.min(400, yZero * 400))
    })

    const yAxisPos = computed(() => {
      const xRange = xMax.value - xMin.value
      const xZero = -xMin.value / xRange
      return Math.max(0, Math.min(600, xZero * 600))
    })

    // 计算刻度
    const xTicks = computed(() => {
      const ticks = []
      const range = xMax.value - xMin.value
      const step = range / 10
      
      for (let i = 0; i <= 10; i++) {
        const value = xMin.value + i * step
        const pos = (i / 10) * 600
        ticks.push({
          pos,
          label: value.toFixed(1)
        })
      }
      return ticks
    })

    const yTicks = computed(() => {
      const ticks = []
      const range = yMax.value - yMin.value
      const step = range / 10
      
      for (let i = 0; i <= 10; i++) {
        const value = yMax.value - i * step // Y轴从上到下
        const pos = (i / 10) * 400
        ticks.push({
          pos,
          label: value.toFixed(1)
        })
      }
      return ticks
    })

    const plotFunction = async () => {
      if (!functionExpression.value.trim()) return

      loading.value = true
      error.value = ''
      functionPath.value = ''

      try {
        const points = []
        const numPoints = 1000
        const xRange = xMax.value - xMin.value
        const yRange = yMax.value - yMin.value

        for (let i = 0; i <= numPoints; i++) {
          const x = xMin.value + (i / numPoints) * xRange
          
          try {
            const y = evaluateFunction(functionExpression.value, x)
            
            if (isFinite(y) && y >= yMin.value && y <= yMax.value) {
              const screenX = (x - xMin.value) / xRange * 600
              const screenY = (yMax.value - y) / yRange * 400
              points.push({ x: screenX, y: screenY })
            }
          } catch (err) {
            // 跳过无效点
            continue
          }
        }

        if (points.length === 0) {
          throw new Error('无法绘制函数：没有有效的数据点')
        }

        // 生成SVG路径
        let path = `M ${points[0].x} ${points[0].y}`
        for (let i = 1; i < points.length; i++) {
          path += ` L ${points[i].x} ${points[i].y}`
        }
        
        functionPath.value = path
      } catch (err) {
        error.value = `绘图错误: ${err.message}`
      } finally {
        loading.value = false
      }
    }

    const evaluateFunction = (expression, x) => {
      // 简单的函数求值器
      let expr = expression
        .replace(/\^/g, '**')
        .replace(/sin/g, 'Math.sin')
        .replace(/cos/g, 'Math.cos')
        .replace(/tan/g, 'Math.tan')
        .replace(/exp/g, 'Math.exp')
        .replace(/log/g, 'Math.log10')
        .replace(/ln/g, 'Math.log')
        .replace(/sqrt/g, 'Math.sqrt')
        .replace(/abs/g, 'Math.abs')
        .replace(/pi/g, 'Math.PI')
        .replace(/e(?![a-zA-Z])/g, 'Math.E')
        .replace(/x/g, `(${x})`)

      // 安全求值
      try {
        return Function(`"use strict"; return (${expr})`)()
      } catch (err) {
        throw new Error(`表达式求值错误: ${err.message}`)
      }
    }

    const loadExample = (example) => {
      functionExpression.value = example.expression
      
      // 根据函数类型调整范围
      if (example.expression.includes('tan')) {
        xMin.value = -Math.PI
        xMax.value = Math.PI
        yMin.value = -10
        yMax.value = 10
      } else if (example.expression.includes('exp')) {
        xMin.value = -3
        xMax.value = 3
        yMin.value = 0
        yMax.value = 20
      } else if (example.expression.includes('log')) {
        xMin.value = 0.1
        xMax.value = 10
        yMin.value = -2
        yMax.value = 2
      } else if (example.expression.includes('1/x')) {
        xMin.value = -5
        xMax.value = 5
        yMin.value = -5
        yMax.value = 5
      } else {
        xMin.value = -10
        xMax.value = 10
        yMin.value = -10
        yMax.value = 10
      }
    }

    const resetZoom = () => {
      xMin.value = -10
      xMax.value = 10
      yMin.value = -10
      yMax.value = 10
    }

    const exportPlot = () => {
      if (!plotSvg.value) return
      
      const svgData = new XMLSerializer().serializeToString(plotSvg.value)
      const svgBlob = new Blob([svgData], { type: 'image/svg+xml;charset=utf-8' })
      const svgUrl = URL.createObjectURL(svgBlob)
      
      const downloadLink = document.createElement('a')
      downloadLink.href = svgUrl
      downloadLink.download = `function-plot-${Date.now()}.svg`
      document.body.appendChild(downloadLink)
      downloadLink.click()
      document.body.removeChild(downloadLink)
      URL.revokeObjectURL(svgUrl)
    }

    onMounted(() => {
      // 初始绘制
      plotFunction()
    })

    return {
      functionExpression,
      xMin,
      xMax,
      yMin,
      yMax,
      showGrid,
      showAxes,
      showLabels,
      loading,
      error,
      functionPath,
      plotSvg,
      examples,
      xAxisPos,
      yAxisPos,
      xTicks,
      yTicks,
      plotFunction,
      loadExample,
      resetZoom,
      exportPlot
    }
  }
}
</script>

<style scoped>
.function-curve {
  filter: drop-shadow(0 1px 2px rgba(0, 0, 0, 0.1));
}

.plot-container {
  position: relative;
  overflow: hidden;
}
</style>