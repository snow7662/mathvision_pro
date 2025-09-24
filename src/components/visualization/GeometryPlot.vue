<template>
  <div class="p-6">
    <div class="mb-6">
      <h2 class="text-2xl font-bold text-gray-900 mb-2">几何绘图</h2>
      <p class="text-gray-600">绘制点、线、圆、多边形等几何图形</p>
    </div>

    <div class="grid grid-cols-1 lg:grid-cols-3 gap-6">
      <!-- 控制面板 -->
      <div class="lg:col-span-1 space-y-4">
        <!-- 图形类型选择 -->
        <div class="bg-gray-50 rounded-lg p-4">
          <label class="block text-sm font-medium text-gray-700 mb-3">图形类型</label>
          <div class="grid grid-cols-2 gap-2">
            <button
              v-for="shape in shapeTypes"
              :key="shape.type"
              @click="selectedShape = shape.type"
              :class="[
                'text-xs px-3 py-2 rounded border transition-colors',
                selectedShape === shape.type 
                  ? 'bg-primary-500 text-white border-primary-500' 
                  : 'bg-white text-gray-700 border-gray-300 hover:bg-gray-50'
              ]"
            >
              {{ shape.name }}
            </button>
          </div>
        </div>

        <!-- 参数输入 -->
        <div class="bg-gray-50 rounded-lg p-4">
          <label class="block text-sm font-medium text-gray-700 mb-3">参数设置</label>
          
          <!-- 点 -->
          <div v-if="selectedShape === 'point'" class="space-y-3">
            <div class="grid grid-cols-2 gap-2">
              <div>
                <label class="block text-xs text-gray-600 mb-1">X 坐标</label>
                <input
                  v-model.number="pointX"
                  type="number"
                  step="any"
                  class="w-full px-2 py-1 text-sm border border-gray-300 rounded focus:outline-none focus:ring-1 focus:ring-primary-500"
                />
              </div>
              <div>
                <label class="block text-xs text-gray-600 mb-1">Y 坐标</label>
                <input
                  v-model.number="pointY"
                  type="number"
                  step="any"
                  class="w-full px-2 py-1 text-sm border border-gray-300 rounded focus:outline-none focus:ring-1 focus:ring-primary-500"
                />
              </div>
            </div>
          </div>

          <!-- 直线 -->
          <div v-else-if="selectedShape === 'line'" class="space-y-3">
            <div class="grid grid-cols-2 gap-2">
              <div>
                <label class="block text-xs text-gray-600 mb-1">起点 X</label>
                <input
                  v-model.number="lineX1"
                  type="number"
                  step="any"
                  class="w-full px-2 py-1 text-sm border border-gray-300 rounded focus:outline-none focus:ring-1 focus:ring-primary-500"
                />
              </div>
              <div>
                <label class="block text-xs text-gray-600 mb-1">起点 Y</label>
                <input
                  v-model.number="lineY1"
                  type="number"
                  step="any"
                  class="w-full px-2 py-1 text-sm border border-gray-300 rounded focus:outline-none focus:ring-1 focus:ring-primary-500"
                />
              </div>
              <div>
                <label class="block text-xs text-gray-600 mb-1">终点 X</label>
                <input
                  v-model.number="lineX2"
                  type="number"
                  step="any"
                  class="w-full px-2 py-1 text-sm border border-gray-300 rounded focus:outline-none focus:ring-1 focus:ring-primary-500"
                />
              </div>
              <div>
                <label class="block text-xs text-gray-600 mb-1">终点 Y</label>
                <input
                  v-model.number="lineY2"
                  type="number"
                  step="any"
                  class="w-full px-2 py-1 text-sm border border-gray-300 rounded focus:outline-none focus:ring-1 focus:ring-primary-500"
                />
              </div>
            </div>
          </div>

          <!-- 圆 -->
          <div v-else-if="selectedShape === 'circle'" class="space-y-3">
            <div class="grid grid-cols-3 gap-2">
              <div>
                <label class="block text-xs text-gray-600 mb-1">圆心 X</label>
                <input
                  v-model.number="circleX"
                  type="number"
                  step="any"
                  class="w-full px-2 py-1 text-sm border border-gray-300 rounded focus:outline-none focus:ring-1 focus:ring-primary-500"
                />
              </div>
              <div>
                <label class="block text-xs text-gray-600 mb-1">圆心 Y</label>
                <input
                  v-model.number="circleY"
                  type="number"
                  step="any"
                  class="w-full px-2 py-1 text-sm border border-gray-300 rounded focus:outline-none focus:ring-1 focus:ring-primary-500"
                />
              </div>
              <div>
                <label class="block text-xs text-gray-600 mb-1">半径</label>
                <input
                  v-model.number="circleR"
                  type="number"
                  step="any"
                  min="0"
                  class="w-full px-2 py-1 text-sm border border-gray-300 rounded focus:outline-none focus:ring-1 focus:ring-primary-500"
                />
              </div>
            </div>
          </div>

          <!-- 矩形 -->
          <div v-else-if="selectedShape === 'rectangle'" class="space-y-3">
            <div class="grid grid-cols-2 gap-2">
              <div>
                <label class="block text-xs text-gray-600 mb-1">左上角 X</label>
                <input
                  v-model.number="rectX"
                  type="number"
                  step="any"
                  class="w-full px-2 py-1 text-sm border border-gray-300 rounded focus:outline-none focus:ring-1 focus:ring-primary-500"
                />
              </div>
              <div>
                <label class="block text-xs text-gray-600 mb-1">左上角 Y</label>
                <input
                  v-model.number="rectY"
                  type="number"
                  step="any"
                  class="w-full px-2 py-1 text-sm border border-gray-300 rounded focus:outline-none focus:ring-1 focus:ring-primary-500"
                />
              </div>
              <div>
                <label class="block text-xs text-gray-600 mb-1">宽度</label>
                <input
                  v-model.number="rectWidth"
                  type="number"
                  step="any"
                  min="0"
                  class="w-full px-2 py-1 text-sm border border-gray-300 rounded focus:outline-none focus:ring-1 focus:ring-primary-500"
                />
              </div>
              <div>
                <label class="block text-xs text-gray-600 mb-1">高度</label>
                <input
                  v-model.number="rectHeight"
                  type="number"
                  step="any"
                  min="0"
                  class="w-full px-2 py-1 text-sm border border-gray-300 rounded focus:outline-none focus:ring-1 focus:ring-primary-500"
                />
              </div>
            </div>
          </div>

          <!-- 椭圆 -->
          <div v-else-if="selectedShape === 'ellipse'" class="space-y-3">
            <div class="grid grid-cols-2 gap-2">
              <div>
                <label class="block text-xs text-gray-600 mb-1">中心 X</label>
                <input
                  v-model.number="ellipseX"
                  type="number"
                  step="any"
                  class="w-full px-2 py-1 text-sm border border-gray-300 rounded focus:outline-none focus:ring-1 focus:ring-primary-500"
                />
              </div>
              <div>
                <label class="block text-xs text-gray-600 mb-1">中心 Y</label>
                <input
                  v-model.number="ellipseY"
                  type="number"
                  step="any"
                  class="w-full px-2 py-1 text-sm border border-gray-300 rounded focus:outline-none focus:ring-1 focus:ring-primary-500"
                />
              </div>
              <div>
                <label class="block text-xs text-gray-600 mb-1">长半轴</label>
                <input
                  v-model.number="ellipseA"
                  type="number"
                  step="any"
                  min="0"
                  class="w-full px-2 py-1 text-sm border border-gray-300 rounded focus:outline-none focus:ring-1 focus:ring-primary-500"
                />
              </div>
              <div>
                <label class="block text-xs text-gray-600 mb-1">短半轴</label>
                <input
                  v-model.number="ellipseB"
                  type="number"
                  step="any"
                  min="0"
                  class="w-full px-2 py-1 text-sm border border-gray-300 rounded focus:outline-none focus:ring-1 focus:ring-primary-500"
                />
              </div>
            </div>
          </div>
        </div>

        <!-- 样式设置 -->
        <div class="bg-gray-50 rounded-lg p-4">
          <label class="block text-sm font-medium text-gray-700 mb-3">样式设置</label>
          <div class="space-y-3">
            <div>
              <label class="block text-xs text-gray-600 mb-1">颜色</label>
              <input
                v-model="shapeColor"
                type="color"
                class="w-full h-8 border border-gray-300 rounded"
              />
            </div>
            <div>
              <label class="block text-xs text-gray-600 mb-1">线条粗细</label>
              <input
                v-model.number="strokeWidth"
                type="range"
                min="1"
                max="10"
                class="w-full"
              />
              <div class="text-xs text-gray-500 text-center">{{ strokeWidth }}px</div>
            </div>
            <div>
              <label class="flex items-center">
                <input
                  v-model="fillShape"
                  type="checkbox"
                  class="mr-2"
                />
                <span class="text-sm">填充图形</span>
              </label>
            </div>
          </div>
        </div>

        <!-- 操作按钮 -->
        <div class="space-y-2">
          <button
            @click="addShape"
            class="w-full bg-primary-600 text-white py-2 rounded-lg font-medium hover:bg-primary-700 transition-colors"
          >
            添加图形
          </button>
          <button
            @click="clearAll"
            class="w-full bg-red-500 text-white py-2 rounded-lg font-medium hover:bg-red-600 transition-colors"
          >
            清除所有
          </button>
        </div>

        <!-- 预设图形 -->
        <div class="bg-blue-50 rounded-lg p-4">
          <h3 class="text-sm font-medium text-gray-700 mb-2">预设图形</h3>
          <div class="space-y-1">
            <button
              v-for="preset in presets"
              :key="preset.name"
              @click="loadPreset(preset)"
              class="block w-full text-left text-xs bg-white p-2 rounded border hover:bg-gray-50 transition-colors"
            >
              <div class="font-medium text-primary-600">{{ preset.name }}</div>
              <div class="text-gray-600">{{ preset.description }}</div>
            </button>
          </div>
        </div>
      </div>

      <!-- 绘图区域 -->
      <div class="lg:col-span-2">
        <div class="bg-white rounded-lg shadow-sm border p-4">
          <div class="flex justify-between items-center mb-4">
            <h3 class="text-lg font-semibold text-gray-900">几何图形</h3>
            <div class="space-x-2">
              <button
                @click="resetView"
                class="text-xs bg-gray-500 text-white px-3 py-1 rounded hover:bg-gray-600 transition-colors"
              >
                重置视图
              </button>
              <button
                @click="exportSvg"
                class="text-xs bg-green-500 text-white px-3 py-1 rounded hover:bg-green-600 transition-colors"
              >
                导出SVG
              </button>
            </div>
          </div>
          
          <!-- SVG 绘图区域 -->
          <div class="plot-container bg-gray-50 border rounded" style="height: 500px;">
            <svg
              ref="geometrySvg"
              width="100%"
              height="100%"
              viewBox="-200 -200 400 400"
              class="w-full h-full bg-white"
            >
              <!-- 网格 -->
              <defs>
                <pattern id="grid" width="20" height="20" patternUnits="userSpaceOnUse">
                  <path d="M 20 0 L 0 0 0 20" fill="none" stroke="#e5e7eb" stroke-width="0.5"/>
                </pattern>
              </defs>
              <rect x="-200" y="-200" width="400" height="400" fill="url(#grid)" />
              
              <!-- 坐标轴 -->
              <line x1="-200" y1="0" x2="200" y2="0" stroke="#9ca3af" stroke-width="1"/>
              <line x1="0" y1="-200" x2="0" y2="200" stroke="#9ca3af" stroke-width="1"/>
              
              <!-- 坐标轴标签 -->
              <g class="text-xs fill-gray-600">
                <text x="190" y="-5" text-anchor="end">X</text>
                <text x="5" y="-190" text-anchor="start">Y</text>
              </g>
              
              <!-- 刻度 -->
              <g stroke="#9ca3af" stroke-width="0.5">
                <g v-for="i in 20" :key="'x-tick-' + i">
                  <line :x1="(i-10)*20" y1="-2" :x2="(i-10)*20" y2="2"/>
                  <text :x="(i-10)*20" y="12" text-anchor="middle" class="text-xs fill-gray-500">
                    {{ (i-10)*2 }}
                  </text>
                </g>
                <g v-for="i in 20" :key="'y-tick-' + i">
                  <line x1="-2" :y1="(i-10)*20" x2="2" :y2="(i-10)*20"/>
                  <text x="-8" :y="(i-10)*20 + 3" text-anchor="end" class="text-xs fill-gray-500">
                    {{ (10-i)*2 }}
                  </text>
                </g>
              </g>
              
              <!-- 绘制的图形 -->
              <g v-for="(shape, index) in shapes" :key="index">
                <!-- 点 -->
                <circle
                  v-if="shape.type === 'point'"
                  :cx="shape.x * 10"
                  :cy="-shape.y * 10"
                  :r="shape.strokeWidth"
                  :fill="shape.color"
                />
                
                <!-- 直线 -->
                <line
                  v-else-if="shape.type === 'line'"
                  :x1="shape.x1 * 10"
                  :y1="-shape.y1 * 10"
                  :x2="shape.x2 * 10"
                  :y2="-shape.y2 * 10"
                  :stroke="shape.color"
                  :stroke-width="shape.strokeWidth"
                  fill="none"
                />
                
                <!-- 圆 -->
                <circle
                  v-else-if="shape.type === 'circle'"
                  :cx="shape.x * 10"
                  :cy="-shape.y * 10"
                  :r="shape.r * 10"
                  :stroke="shape.color"
                  :stroke-width="shape.strokeWidth"
                  :fill="shape.fill ? shape.color : 'none'"
                  :fill-opacity="shape.fill ? 0.3 : 0"
                />
                
                <!-- 矩形 -->
                <rect
                  v-else-if="shape.type === 'rectangle'"
                  :x="shape.x * 10"
                  :y="-shape.y * 10 - shape.height * 10"
                  :width="shape.width * 10"
                  :height="shape.height * 10"
                  :stroke="shape.color"
                  :stroke-width="shape.strokeWidth"
                  :fill="shape.fill ? shape.color : 'none'"
                  :fill-opacity="shape.fill ? 0.3 : 0"
                />
                
                <!-- 椭圆 -->
                <ellipse
                  v-else-if="shape.type === 'ellipse'"
                  :cx="shape.x * 10"
                  :cy="-shape.y * 10"
                  :rx="shape.a * 10"
                  :ry="shape.b * 10"
                  :stroke="shape.color"
                  :stroke-width="shape.strokeWidth"
                  :fill="shape.fill ? shape.color : 'none'"
                  :fill-opacity="shape.fill ? 0.3 : 0"
                />
              </g>
              
              <!-- 空状态 -->
              <text v-if="shapes.length === 0" x="0" y="0" text-anchor="middle" class="text-sm fill-gray-500">
                选择图形类型并设置参数，然后点击添加图形
              </text>
            </svg>
          </div>
        </div>
      </div>
    </div>
  </div>
</template>

<script>
import { ref } from 'vue'

export default {
  name: 'GeometryPlot',
  setup() {
    const selectedShape = ref('point')
    const shapes = ref([])
    const geometrySvg = ref(null)

    // 图形类型
    const shapeTypes = [
      { type: 'point', name: '点' },
      { type: 'line', name: '直线' },
      { type: 'circle', name: '圆' },
      { type: 'rectangle', name: '矩形' },
      { type: 'ellipse', name: '椭圆' },
      { type: 'triangle', name: '三角形' }
    ]

    // 参数
    const pointX = ref(0)
    const pointY = ref(0)
    const lineX1 = ref(-5)
    const lineY1 = ref(-5)
    const lineX2 = ref(5)
    const lineY2 = ref(5)
    const circleX = ref(0)
    const circleY = ref(0)
    const circleR = ref(3)
    const rectX = ref(-3)
    const rectY = ref(3)
    const rectWidth = ref(6)
    const rectHeight = ref(4)
    const ellipseX = ref(0)
    const ellipseY = ref(0)
    const ellipseA = ref(4)
    const ellipseB = ref(2)

    // 样式
    const shapeColor = ref('#3b82f6')
    const strokeWidth = ref(2)
    const fillShape = ref(false)

    // 预设图形
    const presets = [
      {
        name: '坐标系原点',
        description: '在原点绘制一个点',
        shapes: [{ type: 'point', x: 0, y: 0, color: '#ef4444', strokeWidth: 4 }]
      },
      {
        name: '单位圆',
        description: '半径为1的圆',
        shapes: [{ type: 'circle', x: 0, y: 0, r: 1, color: '#3b82f6', strokeWidth: 2, fill: false }]
      },
      {
        name: '正方形',
        description: '边长为4的正方形',
        shapes: [{ type: 'rectangle', x: -2, y: 2, width: 4, height: 4, color: '#10b981', strokeWidth: 2, fill: false }]
      },
      {
        name: '坐标轴',
        description: 'X轴和Y轴',
        shapes: [
          { type: 'line', x1: -10, y1: 0, x2: 10, y2: 0, color: '#374151', strokeWidth: 2 },
          { type: 'line', x1: 0, y1: -10, x2: 0, y2: 10, color: '#374151', strokeWidth: 2 }
        ]
      }
    ]

    const addShape = () => {
      const shape = {
        type: selectedShape.value,
        color: shapeColor.value,
        strokeWidth: strokeWidth.value,
        fill: fillShape.value
      }

      switch (selectedShape.value) {
        case 'point':
          Object.assign(shape, { x: pointX.value, y: pointY.value })
          break
        case 'line':
          Object.assign(shape, { 
            x1: lineX1.value, y1: lineY1.value, 
            x2: lineX2.value, y2: lineY2.value 
          })
          break
        case 'circle':
          Object.assign(shape, { 
            x: circleX.value, y: circleY.value, r: circleR.value 
          })
          break
        case 'rectangle':
          Object.assign(shape, { 
            x: rectX.value, y: rectY.value, 
            width: rectWidth.value, height: rectHeight.value 
          })
          break
        case 'ellipse':
          Object.assign(shape, { 
            x: ellipseX.value, y: ellipseY.value, 
            a: ellipseA.value, b: ellipseB.value 
          })
          break
      }

      shapes.value.push(shape)
    }

    const clearAll = () => {
      shapes.value = []
    }

    const resetView = () => {
      // 重置视图到默认状态
      if (geometrySvg.value) {
        geometrySvg.value.setAttribute('viewBox', '-200 -200 400 400')
      }
    }

    const loadPreset = (preset) => {
      shapes.value = [...preset.shapes]
    }

    const exportSvg = () => {
      if (!geometrySvg.value) return
      
      const svgData = new XMLSerializer().serializeToString(geometrySvg.value)
      const svgBlob = new Blob([svgData], { type: 'image/svg+xml;charset=utf-8' })
      const svgUrl = URL.createObjectURL(svgBlob)
      
      const downloadLink = document.createElement('a')
      downloadLink.href = svgUrl
      downloadLink.download = `geometry-plot-${Date.now()}.svg`
      document.body.appendChild(downloadLink)
      downloadLink.click()
      document.body.removeChild(downloadLink)
      URL.revokeObjectURL(svgUrl)
    }

    return {
      selectedShape,
      shapes,
      geometrySvg,
      shapeTypes,
      pointX,
      pointY,
      lineX1,
      lineY1,
      lineX2,
      lineY2,
      circleX,
      circleY,
      circleR,
      rectX,
      rectY,
      rectWidth,
      rectHeight,
      ellipseX,
      ellipseY,
      ellipseA,
      ellipseB,
      shapeColor,
      strokeWidth,
      fillShape,
      presets,
      addShape,
      clearAll,
      resetView,
      loadPreset,
      exportSvg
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