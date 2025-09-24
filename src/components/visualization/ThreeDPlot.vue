<template>
  <div class="p-6">
    <div class="mb-6">
      <h2 class="text-2xl font-bold text-gray-900 mb-2">3D可视化</h2>
      <p class="text-gray-600">绘制三维函数曲面、3D散点图等立体图形</p>
    </div>

    <div class="grid grid-cols-1 lg:grid-cols-3 gap-6">
      <!-- 控制面板 -->
      <div class="lg:col-span-1 space-y-4">
        <!-- 3D类型选择 -->
        <div class="bg-gray-50 rounded-lg p-4">
          <label class="block text-sm font-medium text-gray-700 mb-3">3D图形类型</label>
          <div class="space-y-2">
            <label class="flex items-center">
              <input
                v-model="plotType"
                type="radio"
                value="surface"
                class="mr-2"
              />
              <span class="text-sm">曲面图</span>
            </label>
            <label class="flex items-center">
              <input
                v-model="plotType"
                type="radio"
                value="wireframe"
                class="mr-2"
              />
              <span class="text-sm">线框图</span>
            </label>
            <label class="flex items-center">
              <input
                v-model="plotType"
                type="radio"
                value="scatter3d"
                class="mr-2"
              />
              <span class="text-sm">3D散点图</span>
            </label>
            <label class="flex items-center">
              <input
                v-model="plotType"
                type="radio"
                value="parametric"
                class="mr-2"
              />
              <span class="text-sm">参数曲面</span>
            </label>
          </div>
        </div>

        <!-- 函数输入 -->
        <div v-if="plotType === 'surface' || plotType === 'wireframe'" class="bg-gray-50 rounded-lg p-4">
          <label class="block text-sm font-medium text-gray-700 mb-2">函数表达式</label>
          <input
            v-model="functionExpression"
            type="text"
            placeholder="如: x^2 + y^2, sin(x)*cos(y)"
            class="w-full px-3 py-2 border border-gray-300 rounded-md focus:outline-none focus:ring-2 focus:ring-primary-500"
          />
          <div class="mt-2 text-xs text-gray-500">
            z = f(x, y)，支持: +, -, *, /, ^, sin, cos, exp, sqrt
          </div>
        </div>

        <!-- 参数方程输入 -->
        <div v-if="plotType === 'parametric'" class="bg-gray-50 rounded-lg p-4">
          <label class="block text-sm font-medium text-gray-700 mb-2">参数方程</label>
          <div class="space-y-2">
            <input
              v-model="parametricX"
              type="text"
              placeholder="x(u,v) = u*cos(v)"
              class="w-full px-2 py-1 text-sm border border-gray-300 rounded focus:outline-none focus:ring-1 focus:ring-primary-500"
            />
            <input
              v-model="parametricY"
              type="text"
              placeholder="y(u,v) = u*sin(v)"
              class="w-full px-2 py-1 text-sm border border-gray-300 rounded focus:outline-none focus:ring-1 focus:ring-primary-500"
            />
            <input
              v-model="parametricZ"
              type="text"
              placeholder="z(u,v) = u"
              class="w-full px-2 py-1 text-sm border border-gray-300 rounded focus:outline-none focus:ring-1 focus:ring-primary-500"
            />
          </div>
        </div>

        <!-- 3D数据输入 -->
        <div v-if="plotType === 'scatter3d'" class="bg-gray-50 rounded-lg p-4">
          <label class="block text-sm font-medium text-gray-700 mb-2">3D数据点</label>
          <textarea
            v-model="scatterData"
            rows="6"
            placeholder="每行输入一个3D点，格式: x,y,z&#10;例如:&#10;1,2,3&#10;2,3,4&#10;3,4,5"
            class="w-full px-3 py-2 border border-gray-300 rounded-md focus:outline-none focus:ring-2 focus:ring-primary-500 resize-none text-sm"
          ></textarea>
        </div>

        <!-- 绘图范围 -->
        <div v-if="plotType !== 'scatter3d'" class="bg-gray-50 rounded-lg p-4">
          <label class="block text-sm font-medium text-gray-700 mb-3">绘图范围</label>
          <div class="grid grid-cols-2 gap-2">
            <div>
              <label class="block text-xs text-gray-600 mb-1">X 最小值</label>
              <input
                v-model.number="xMin"
                type="number"
                step="any"
                class="w-full px-2 py-1 text-sm border border-gray-300 rounded focus:outline-none focus:ring-1 focus:ring-primary-500"
              />
            </div>
            <div>
              <label class="block text-xs text-gray-600 mb-1">X 最大值</label>
              <input
                v-model.number="xMax"
                type="number"
                step="any"
                class="w-full px-2 py-1 text-sm border border-gray-300 rounded focus:outline-none focus:ring-1 focus:ring-primary-500"
              />
            </div>
            <div>
              <label class="block text-xs text-gray-600 mb-1">Y 最小值</label>
              <input
                v-model.number="yMin"
                type="number"
                step="any"
                class="w-full px-2 py-1 text-sm border border-gray-300 rounded focus:outline-none focus:ring-1 focus:ring-primary-500"
              />
            </div>
            <div>
              <label class="block text-xs text-gray-600 mb-1">Y 最大值</label>
              <input
                v-model.number="yMax"
                type="number"
                step="any"
                class="w-full px-2 py-1 text-sm border border-gray-300 rounded focus:outline-none focus:ring-1 focus:ring-primary-500"
              />
            </div>
          </div>
        </div>

        <!-- 视角控制 -->
        <div class="bg-gray-50 rounded-lg p-4">
          <label class="block text-sm font-medium text-gray-700 mb-3">视角控制</label>
          <div class="space-y-3">
            <div>
              <label class="block text-xs text-gray-600 mb-1">旋转角度 (θ): {{ rotationTheta }}°</label>
              <input
                v-model.number="rotationTheta"
                type="range"
                min="0"
                max="360"
                class="w-full"
              />
            </div>
            <div>
              <label class="block text-xs text-gray-600 mb-1">倾斜角度 (φ): {{ rotationPhi }}°</label>
              <input
                v-model.number="rotationPhi"
                type="range"
                min="-90"
                max="90"
                class="w-full"
              />
            </div>
            <div>
              <label class="block text-xs text-gray-600 mb-1">缩放: {{ scale }}x</label>
              <input
                v-model.number="scale"
                type="range"
                min="0.5"
                max="3"
                step="0.1"
                class="w-full"
              />
            </div>
          </div>
        </div>

        <!-- 绘图按钮 -->
        <button
          @click="generate3DPlot"
          :disabled="loading"
          class="w-full bg-primary-600 text-white py-2 rounded-lg font-medium hover:bg-primary-700 disabled:bg-gray-400 transition-colors"
        >
          {{ loading ? '生成中...' : '生成3D图形' }}
        </button>

        <!-- 示例函数 -->
        <div class="bg-blue-50 rounded-lg p-4">
          <h3 class="text-sm font-medium text-gray-700 mb-2">示例函数</h3>
          <div class="space-y-1">
            <button
              v-for="example in examples"
              :key="example.name"
              @click="loadExample(example)"
              class="block w-full text-left text-xs bg-white p-2 rounded border hover:bg-gray-50 transition-colors"
            >
              <div class="font-mono text-primary-600 text-xs">{{ example.expression }}</div>
              <div class="text-gray-600">{{ example.description }}</div>
            </button>
          </div>
        </div>
      </div>

      <!-- 3D显示区域 -->
      <div class="lg:col-span-2">
        <div class="bg-white rounded-lg shadow-sm border p-4">
          <div class="flex justify-between items-center mb-4">
            <h3 class="text-lg font-semibold text-gray-900">3D图形</h3>
            <div class="space-x-2">
              <button
                @click="resetView"
                class="text-xs bg-gray-500 text-white px-3 py-1 rounded hover:bg-gray-600 transition-colors"
              >
                重置视角
              </button>
              <button
                @click="export3D"
                class="text-xs bg-green-500 text-white px-3 py-1 rounded hover:bg-green-600 transition-colors"
              >
                导出图像
              </button>
            </div>
          </div>
          
          <!-- SVG 3D渲染区域 -->
          <div class="plot-container bg-gray-50 border rounded" style="height: 500px;">
            <svg
              ref="threeDSvg"
              width="100%"
              height="100%"
              viewBox="0 0 600 400"
              class="w-full h-full bg-white"
            >
              <!-- 3D坐标轴 -->
              <g v-if="show3DAxes" class="axes-3d">
                <line :x1="axesData.x.x1" :y1="axesData.x.y1" :x2="axesData.x.x2" :y2="axesData.x.y2" stroke="#ef4444" stroke-width="2"/>
                <line :x1="axesData.y.x1" :y1="axesData.y.y1" :x2="axesData.y.x2" :y2="axesData.y.y2" stroke="#10b981" stroke-width="2"/>
                <line :x1="axesData.z.x1" :y1="axesData.z.y1" :x2="axesData.z.x2" :y2="axesData.z.y2" stroke="#3b82f6" stroke-width="2"/>
                
                <!-- 坐标轴标签 -->
                <text :x="axesData.x.x2 + 10" :y="axesData.x.y2" class="text-sm fill-red-600">X</text>
                <text :x="axesData.y.x2 + 10" :y="axesData.y.y2" class="text-sm fill-green-600">Y</text>
                <text :x="axesData.z.x2 + 10" :y="axesData.z.y2" class="text-sm fill-blue-600">Z</text>
              </g>

              <!-- 3D网格/曲面 -->
              <g v-if="plotData && (plotType === 'surface' || plotType === 'wireframe')">
                <!-- 网格线 -->
                <g v-if="plotType === 'wireframe'" stroke="#3b82f6" stroke-width="1" fill="none">
                  <path v-for="(path, index) in plotData.wireframe" :key="index" :d="path"/>
                </g>
                
                <!-- 曲面 -->
                <g v-if="plotType === 'surface'">
                  <polygon
                    v-for="(face, index) in plotData.faces"
                    :key="index"
                    :points="face.points"
                    :fill="face.color"
                    :fill-opacity="0.7"
                    stroke="#1d4ed8"
                    stroke-width="0.5"
                  />
                </g>
              </g>

              <!-- 3D散点 -->
              <g v-if="plotData && plotType === 'scatter3d'">
                <circle
                  v-for="(point, index) in plotData.points"
                  :key="index"
                  :cx="point.x"
                  :cy="point.y"
                  :r="point.size"
                  :fill="point.color"
                  :fill-opacity="0.8"
                />
              </g>

              <!-- 参数曲面 -->
              <g v-if="plotData && plotType === 'parametric'">
                <path
                  v-for="(path, index) in plotData.parametric"
                  :key="index"
                  :d="path"
                  stroke="#3b82f6"
                  stroke-width="1"
                  fill="none"
                />
              </g>

              <!-- 错误信息 -->
              <text v-if="error" x="300" y="200" text-anchor="middle" class="text-sm fill-red-600">
                {{ error }}
              </text>

              <!-- 空状态 -->
              <text v-if="!plotData && !error" x="300" y="200" text-anchor="middle" class="text-sm fill-gray-500">
                选择3D图形类型并设置参数，然后点击生成
              </text>
            </svg>
          </div>

          <!-- 控制说明 -->
          <div class="mt-4 text-xs text-gray-600 bg-gray-50 p-3 rounded">
            <div class="grid grid-cols-2 gap-4">
              <div>
                <strong>视角控制:</strong>
                <div>• θ: 水平旋转角度</div>
                <div>• φ: 垂直倾斜角度</div>
              </div>
              <div>
                <strong>坐标轴:</strong>
                <div>• <span class="text-red-600">红色</span>: X轴</div>
                <div>• <span class="text-green-600">绿色</span>: Y轴</div>
                <div>• <span class="text-blue-600">蓝色</span>: Z轴</div>
              </div>
            </div>
          </div>
        </div>
      </div>
    </div>
  </div>
</template>

<script>
import { ref, computed, watch } from 'vue'

export default {
  name: 'ThreeDPlot',
  setup() {
    const plotType = ref('surface')
    const functionExpression = ref('x^2 + y^2')
    const parametricX = ref('u*cos(v)')
    const parametricY = ref('u*sin(v)')
    const parametricZ = ref('u')
    const scatterData = ref('1,2,3\n2,3,4\n3,4,5\n4,5,6')
    const xMin = ref(-5)
    const xMax = ref(5)
    const yMin = ref(-5)
    const yMax = ref(5)
    const rotationTheta = ref(45)
    const rotationPhi = ref(30)
    const scale = ref(1)
    const loading = ref(false)
    const error = ref('')
    const plotData = ref(null)
    const threeDSvg = ref(null)
    const show3DAxes = ref(true)

    const examples = [
      { name: '抛物面', expression: 'x^2 + y^2', description: '经典抛物面' },
      { name: '马鞍面', expression: 'x^2 - y^2', description: '双曲抛物面' },
      { name: '波浪面', expression: 'sin(x)*cos(y)', description: '三角函数曲面' },
      { name: '高斯函数', expression: 'exp(-(x^2 + y^2))', description: '高斯分布曲面' },
      { name: '锥面', expression: 'sqrt(x^2 + y^2)', description: '圆锥面' },
      { name: '螺旋面', expression: 'x*cos(y)', description: '螺旋曲面' }
    ]

    // 计算3D坐标轴
    const axesData = computed(() => {
      const centerX = 300
      const centerY = 200
      const axisLength = 100 * scale.value
      
      // 3D到2D投影
      const project3D = (x, y, z) => {
        const theta = rotationTheta.value * Math.PI / 180
        const phi = rotationPhi.value * Math.PI / 180
        
        // 旋转变换
        const x1 = x * Math.cos(theta) - y * Math.sin(theta)
        const y1 = x * Math.sin(theta) + y * Math.cos(theta)
        const z1 = z
        
        // 倾斜变换
        const x2 = x1
        const y2 = y1 * Math.cos(phi) - z1 * Math.sin(phi)
        
        return {
          x: centerX + x2,
          y: centerY - y2
        }
      }
      
      const origin = project3D(0, 0, 0)
      const xAxis = project3D(axisLength, 0, 0)
      const yAxis = project3D(0, axisLength, 0)
      const zAxis = project3D(0, 0, axisLength)
      
      return {
        x: { x1: origin.x, y1: origin.y, x2: xAxis.x, y2: xAxis.y },
        y: { x1: origin.x, y1: origin.y, x2: yAxis.x, y2: yAxis.y },
        z: { x1: origin.x, y1: origin.y, x2: zAxis.x, y2: zAxis.y }
      }
    })

    const generate3DPlot = () => {
      loading.value = true
      error.value = ''
      plotData.value = null

      try {
        switch (plotType.value) {
          case 'surface':
          case 'wireframe':
            plotData.value = generateSurface()
            break
          case 'scatter3d':
            plotData.value = generateScatter3D()
            break
          case 'parametric':
            plotData.value = generateParametric()
            break
        }
      } catch (err) {
        error.value = `生成错误: ${err.message}`
      } finally {
        loading.value = false
      }
    }

    const generateSurface = () => {
      const resolution = 20
      const xStep = (xMax.value - xMin.value) / resolution
      const yStep = (yMax.value - yMin.value) / resolution
      
      const points = []
      const faces = []
      const wireframe = []
      
      // 生成网格点
      for (let i = 0; i <= resolution; i++) {
        points[i] = []
        for (let j = 0; j <= resolution; j++) {
          const x = xMin.value + i * xStep
          const y = yMin.value + j * yStep
          
          try {
            const z = evaluateFunction(functionExpression.value, x, y)
            const projected = project3D(x * 20, y * 20, z * 20)
            points[i][j] = { x: projected.x, y: projected.y, z }
          } catch (err) {
            points[i][j] = { x: 0, y: 0, z: 0 }
          }
        }
      }
      
      // 生成面片或线框
      for (let i = 0; i < resolution; i++) {
        for (let j = 0; j < resolution; j++) {
          const p1 = points[i][j]
          const p2 = points[i + 1][j]
          const p3 = points[i + 1][j + 1]
          const p4 = points[i][j + 1]
          
          if (plotType.value === 'surface') {
            // 生成四边形面片
            const avgZ = (p1.z + p2.z + p3.z + p4.z) / 4
            const color = getColorByHeight(avgZ)
            
            faces.push({
              points: `${p1.x},${p1.y} ${p2.x},${p2.y} ${p3.x},${p3.y} ${p4.x},${p4.y}`,
              color
            })
          } else {
            // 生成线框
            wireframe.push(`M ${p1.x} ${p1.y} L ${p2.x} ${p2.y}`)
            wireframe.push(`M ${p1.x} ${p1.y} L ${p4.x} ${p4.y}`)
          }
        }
      }
      
      return plotType.value === 'surface' ? { faces } : { wireframe }
    }

    const generateScatter3D = () => {
      const lines = scatterData.value.trim().split('\n')
      const points = []
      
      lines.forEach(line => {
        const coords = line.split(',').map(s => parseFloat(s.trim()))
        if (coords.length >= 3 && coords.every(c => !isNaN(c))) {
          const projected = project3D(coords[0] * 20, coords[1] * 20, coords[2] * 20)
          points.push({
            x: projected.x,
            y: projected.y,
            size: 4,
            color: getColorByHeight(coords[2])
          })
        }
      })
      
      return { points }
    }

    const generateParametric = () => {
      const resolution = 30
      const parametric = []
      
      for (let i = 0; i <= resolution; i++) {
        for (let j = 0; j <= resolution; j++) {
          const u = (i / resolution) * 4 - 2 // u范围: -2 to 2
          const v = (j / resolution) * 2 * Math.PI // v范围: 0 to 2π
          
          try {
            const x = evaluateParametric(parametricX.value, u, v)
            const y = evaluateParametric(parametricY.value, u, v)
            const z = evaluateParametric(parametricZ.value, u, v)
            
            const projected = project3D(x * 20, y * 20, z * 20)
            
            if (j > 0) {
              const prevU = (i / resolution) * 4 - 2
              const prevV = ((j - 1) / resolution) * 2 * Math.PI
              const prevX = evaluateParametric(parametricX.value, prevU, prevV)
              const prevY = evaluateParametric(parametricY.value, prevU, prevV)
              const prevZ = evaluateParametric(parametricZ.value, prevU, prevV)
              const prevProjected = project3D(prevX * 20, prevY * 20, prevZ * 20)
              
              parametric.push(`M ${prevProjected.x} ${prevProjected.y} L ${projected.x} ${projected.y}`)
            }
          } catch (err) {
            // 跳过无效点
          }
        }
      }
      
      return { parametric }
    }

    const project3D = (x, y, z) => {
      const centerX = 300
      const centerY = 200
      const theta = rotationTheta.value * Math.PI / 180
      const phi = rotationPhi.value * Math.PI / 180
      
      // 3D旋转变换
      const x1 = x * Math.cos(theta) - y * Math.sin(theta)
      const y1 = x * Math.sin(theta) + y * Math.cos(theta)
      const z1 = z
      
      // 倾斜变换
      const x2 = x1 * scale.value
      const y2 = (y1 * Math.cos(phi) - z1 * Math.sin(phi)) * scale.value
      
      return {
        x: centerX + x2,
        y: centerY - y2
      }
    }

    const evaluateFunction = (expression, x, y) => {
      let expr = expression
        .replace(/\^/g, '**')
        .replace(/sin/g, 'Math.sin')
        .replace(/cos/g, 'Math.cos')
        .replace(/tan/g, 'Math.tan')
        .replace(/exp/g, 'Math.exp')
        .replace(/log/g, 'Math.log10')
        .replace(/sqrt/g, 'Math.sqrt')
        .replace(/abs/g, 'Math.abs')
        .replace(/pi/g, 'Math.PI')
        .replace(/e(?![a-zA-Z])/g, 'Math.E')
        .replace(/x/g, `(${x})`)
        .replace(/y/g, `(${y})`)

      return Function(`"use strict"; return (${expr})`)()
    }

    const evaluateParametric = (expression, u, v) => {
      let expr = expression
        .replace(/\^/g, '**')
        .replace(/sin/g, 'Math.sin')
        .replace(/cos/g, 'Math.cos')
        .replace(/tan/g, 'Math.tan')
        .replace(/exp/g, 'Math.exp')
        .replace(/log/g, 'Math.log10')
        .replace(/sqrt/g, 'Math.sqrt')
        .replace(/abs/g, 'Math.abs')
        .replace(/pi/g, 'Math.PI')
        .replace(/e(?![a-zA-Z])/g, 'Math.E')
        .replace(/u/g, `(${u})`)
        .replace(/v/g, `(${v})`)

      return Function(`"use strict"; return (${expr})`)()
    }

    const getColorByHeight = (z) => {
      // 根据高度生成颜色
      const normalized = Math.max(0, Math.min(1, (z + 5) / 10)) // 假设z范围-5到5
      const hue = (1 - normalized) * 240 // 从蓝色到红色
      return `hsl(${hue}, 70%, 50%)`
    }

    const loadExample = (example) => {
      functionExpression.value = example.expression
      plotType.value = 'surface'
    }

    const resetView = () => {
      rotationTheta.value = 45
      rotationPhi.value = 30
      scale.value = 1
    }

    const export3D = () => {
      if (!threeDSvg.value) return
      
      const svgData = new XMLSerializer().serializeToString(threeDSvg.value)
      const svgBlob = new Blob([svgData], { type: 'image/svg+xml;charset=utf-8' })
      const svgUrl = URL.createObjectURL(svgBlob)
      
      const downloadLink = document.createElement('a')
      downloadLink.href = svgUrl
      downloadLink.download = `3d-plot-${Date.now()}.svg`
      document.body.appendChild(downloadLink)
      downloadLink.click()
      document.body.removeChild(downloadLink)
      URL.revokeObjectURL(svgUrl)
    }

    // 监听视角变化，自动重新渲染
    watch([rotationTheta, rotationPhi, scale], () => {
      if (plotData.value) {
        generate3DPlot()
      }
    })

    return {
      plotType,
      functionExpression,
      parametricX,
      parametricY,
      parametricZ,
      scatterData,
      xMin,
      xMax,
      yMin,
      yMax,
      rotationTheta,
      rotationPhi,
      scale,
      loading,
      error,
      plotData,
      threeDSvg,
      show3DAxes,
      examples,
      axesData,
      generate3DPlot,
      loadExample,
      resetView,
      export3D
    }
  }
}
</script>

<style scoped>
.plot-container {
  position: relative;
  overflow: hidden;
}
</style>