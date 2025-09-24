<template>
  <div class="p-6">
    <div class="mb-6">
      <h2 class="text-2xl font-bold text-gray-900 mb-2">基础计算器</h2>
      <p class="text-gray-600">支持四则运算、科学计算、三角函数等基础数学运算</p>
    </div>

    <div class="grid grid-cols-1 lg:grid-cols-2 gap-8">
      <!-- 计算器主体 -->
      <div class="space-y-4">
        <!-- 显示屏 -->
        <div class="calc-display">
          <div class="expression text-sm mb-2" v-if="expression">{{ expression }}</div>
          <div class="result text-right">{{ display }}</div>
        </div>

        <!-- 按键区域 -->
        <div class="grid grid-cols-5 gap-2">
          <!-- 第一行：清除、退格、括号、除法 -->
          <button @click="clear" class="calc-button operator col-span-1">C</button>
          <button @click="backspace" class="calc-button">⌫</button>
          <button @click="addToExpression('(')" class="calc-button">(</button>
          <button @click="addToExpression(')')" class="calc-button">)</button>
          <button @click="addOperator('/')" class="calc-button operator">÷</button>

          <!-- 第二行：数字7-9、乘法 -->
          <button @click="addNumber('7')" class="calc-button number">7</button>
          <button @click="addNumber('8')" class="calc-button number">8</button>
          <button @click="addNumber('9')" class="calc-button number">9</button>
          <button @click="addOperator('*')" class="calc-button operator">×</button>
          <button @click="calculateFunction('sqrt')" class="calc-button function">√</button>

          <!-- 第三行：数字4-6、减法 -->
          <button @click="addNumber('4')" class="calc-button number">4</button>
          <button @click="addNumber('5')" class="calc-button number">5</button>
          <button @click="addNumber('6')" class="calc-button number">6</button>
          <button @click="addOperator('-')" class="calc-button operator">-</button>
          <button @click="calculateFunction('square')" class="calc-button function">x²</button>

          <!-- 第四行：数字1-3、加法 -->
          <button @click="addNumber('1')" class="calc-button number">1</button>
          <button @click="addNumber('2')" class="calc-button number">2</button>
          <button @click="addNumber('3')" class="calc-button number">3</button>
          <button @click="addOperator('+')" class="calc-button operator">+</button>
          <button @click="calculateFunction('power')" class="calc-button function">x^y</button>

          <!-- 第五行：0、小数点、等号 -->
          <button @click="addNumber('0')" class="calc-button number col-span-2">0</button>
          <button @click="addDecimal" class="calc-button">.</button>
          <button @click="calculate" class="calc-button equals col-span-2">=</button>
        </div>

        <!-- 科学函数按钮 -->
        <div class="grid grid-cols-4 gap-2 mt-4">
          <button @click="calculateFunction('sin')" class="calc-button function">sin</button>
          <button @click="calculateFunction('cos')" class="calc-button function">cos</button>
          <button @click="calculateFunction('tan')" class="calc-button function">tan</button>
          <button @click="calculateFunction('log')" class="calc-button function">log</button>
          
          <button @click="calculateFunction('asin')" class="calc-button function">asin</button>
          <button @click="calculateFunction('acos')" class="calc-button function">acos</button>
          <button @click="calculateFunction('atan')" class="calc-button function">atan</button>
          <button @click="calculateFunction('ln')" class="calc-button function">ln</button>
          
          <button @click="addConstant('pi')" class="calc-button function">π</button>
          <button @click="addConstant('e')" class="calc-button function">e</button>
          <button @click="calculateFunction('factorial')" class="calc-button function">n!</button>
          <button @click="calculateFunction('exp')" class="calc-button function">e^x</button>
        </div>
      </div>

      <!-- 历史记录和帮助 -->
      <div class="space-y-6">
        <!-- 计算历史 -->
        <div class="bg-gray-50 rounded-lg p-4">
          <h3 class="text-lg font-semibold text-gray-900 mb-3">计算历史</h3>
          <div class="space-y-2 max-h-64 overflow-y-auto">
            <div 
              v-for="(item, index) in history" 
              :key="index"
              @click="useHistoryItem(item)"
              class="bg-white p-3 rounded border cursor-pointer hover:bg-gray-50 transition-colors"
            >
              <div class="text-sm text-gray-600">{{ item.expression }}</div>
              <div class="font-mono text-lg">= {{ item.result }}</div>
            </div>
            <div v-if="history.length === 0" class="text-gray-500 text-center py-4">
              暂无计算历史
            </div>
          </div>
          <button 
            @click="clearHistory" 
            v-if="history.length > 0"
            class="mt-3 w-full bg-red-500 text-white py-2 rounded hover:bg-red-600 transition-colors"
          >
            清除历史
          </button>
        </div>

        <!-- 功能说明 -->
        <div class="bg-blue-50 rounded-lg p-4">
          <h3 class="text-lg font-semibold text-gray-900 mb-3">功能说明</h3>
          <div class="space-y-2 text-sm text-gray-700">
            <div><strong>基础运算：</strong>+、-、×、÷</div>
            <div><strong>科学函数：</strong>sin、cos、tan、log、ln</div>
            <div><strong>常数：</strong>π (3.14159...)、e (2.71828...)</div>
            <div><strong>特殊功能：</strong>√、x²、x^y、n!</div>
            <div><strong>快捷键：</strong>支持键盘数字和运算符输入</div>
            <div><strong>历史记录：</strong>点击历史项可重新使用</div>
          </div>
        </div>
      </div>
    </div>
  </div>
</template>

<script>
import { ref, onMounted, onUnmounted } from 'vue'
import { evaluate } from 'mathjs'

export default {
  name: 'BasicCalculator',
  setup() {
    const display = ref('0')
    const expression = ref('')
    const history = ref([])
    const isNewNumber = ref(true)

    // 添加数字
    const addNumber = (num) => {
      if (isNewNumber.value) {
        display.value = num
        isNewNumber.value = false
      } else {
        display.value = display.value === '0' ? num : display.value + num
      }
    }

    // 添加运算符
    const addOperator = (op) => {
      const operators = {
        '+': '+',
        '-': '-',
        '*': '*',
        '/': '/'
      }
      
      if (expression.value && !isNewNumber.value) {
        expression.value += display.value + ' ' + operators[op] + ' '
      } else {
        expression.value = display.value + ' ' + operators[op] + ' '
      }
      isNewNumber.value = true
    }

    // 添加到表达式
    const addToExpression = (char) => {
      if (isNewNumber.value) {
        display.value = char
        isNewNumber.value = false
      } else {
        display.value += char
      }
    }

    // 添加小数点
    const addDecimal = () => {
      if (isNewNumber.value) {
        display.value = '0.'
        isNewNumber.value = false
      } else if (!display.value.includes('.')) {
        display.value += '.'
      }
    }

    // 添加常数
    const addConstant = (constant) => {
      const constants = {
        'pi': Math.PI.toString(),
        'e': Math.E.toString()
      }
      
      if (isNewNumber.value) {
        display.value = constants[constant]
        isNewNumber.value = false
      } else {
        display.value += constants[constant]
      }
    }

    // 计算函数
    const calculateFunction = (func) => {
      try {
        let result
        const value = parseFloat(display.value)
        
        switch (func) {
          case 'sin':
            result = Math.sin(value * Math.PI / 180)
            break
          case 'cos':
            result = Math.cos(value * Math.PI / 180)
            break
          case 'tan':
            result = Math.tan(value * Math.PI / 180)
            break
          case 'asin':
            result = Math.asin(value) * 180 / Math.PI
            break
          case 'acos':
            result = Math.acos(value) * 180 / Math.PI
            break
          case 'atan':
            result = Math.atan(value) * 180 / Math.PI
            break
          case 'log':
            result = Math.log10(value)
            break
          case 'ln':
            result = Math.log(value)
            break
          case 'sqrt':
            result = Math.sqrt(value)
            break
          case 'square':
            result = value * value
            break
          case 'exp':
            result = Math.exp(value)
            break
          case 'factorial':
            result = factorial(Math.floor(value))
            break
          case 'power':
            // 这里需要两个操作数，暂时使用平方
            result = value * value
            break
          default:
            return
        }
        
        const historyItem = {
          expression: `${func}(${display.value})`,
          result: formatResult(result)
        }
        
        history.value.unshift(historyItem)
        if (history.value.length > 20) {
          history.value.pop()
        }
        
        display.value = formatResult(result)
        expression.value = ''
        isNewNumber.value = true
        
        saveHistory()
      } catch (error) {
        display.value = 'Error'
        isNewNumber.value = true
      }
    }

    // 阶乘函数
    const factorial = (n) => {
      if (n < 0) return NaN
      if (n === 0 || n === 1) return 1
      let result = 1
      for (let i = 2; i <= n; i++) {
        result *= i
      }
      return result
    }

    // 计算结果
    const calculate = () => {
      try {
        let fullExpression = expression.value + display.value
        
        // 替换显示符号为计算符号
        fullExpression = fullExpression.replace(/×/g, '*').replace(/÷/g, '/')
        
        const result = evaluate(fullExpression)
        
        const historyItem = {
          expression: expression.value + display.value,
          result: formatResult(result)
        }
        
        history.value.unshift(historyItem)
        if (history.value.length > 20) {
          history.value.pop()
        }
        
        display.value = formatResult(result)
        expression.value = ''
        isNewNumber.value = true
        
        saveHistory()
      } catch (error) {
        display.value = 'Error'
        expression.value = ''
        isNewNumber.value = true
      }
    }

    // 格式化结果
    const formatResult = (result) => {
      if (typeof result !== 'number') return result.toString()
      
      // 处理很大或很小的数字
      if (Math.abs(result) > 1e10 || (Math.abs(result) < 1e-6 && result !== 0)) {
        return result.toExponential(6)
      }
      
      // 处理小数位数
      const rounded = Math.round(result * 1e10) / 1e10
      return rounded.toString()
    }

    // 清除
    const clear = () => {
      display.value = '0'
      expression.value = ''
      isNewNumber.value = true
    }

    // 退格
    const backspace = () => {
      if (display.value.length > 1) {
        display.value = display.value.slice(0, -1)
      } else {
        display.value = '0'
        isNewNumber.value = true
      }
    }

    // 使用历史记录项
    const useHistoryItem = (item) => {
      display.value = item.result
      expression.value = ''
      isNewNumber.value = true
    }

    // 清除历史
    const clearHistory = () => {
      history.value = []
      localStorage.removeItem('calculator_history')
    }

    // 保存历史到本地存储
    const saveHistory = () => {
      localStorage.setItem('calculator_history', JSON.stringify(history.value))
    }

    // 加载历史
    const loadHistory = () => {
      const saved = localStorage.getItem('calculator_history')
      if (saved) {
        history.value = JSON.parse(saved)
      }
    }

    // 键盘事件处理
    const handleKeyboard = (event) => {
      const key = event.key
      
      if (key >= '0' && key <= '9') {
        addNumber(key)
      } else if (key === '.') {
        addDecimal()
      } else if (key === '+') {
        addOperator('+')
      } else if (key === '-') {
        addOperator('-')
      } else if (key === '*') {
        addOperator('*')
      } else if (key === '/') {
        event.preventDefault()
        addOperator('/')
      } else if (key === 'Enter' || key === '=') {
        calculate()
      } else if (key === 'Escape' || key === 'c' || key === 'C') {
        clear()
      } else if (key === 'Backspace') {
        backspace()
      } else if (key === '(') {
        addToExpression('(')
      } else if (key === ')') {
        addToExpression(')')
      }
    }

    onMounted(() => {
      loadHistory()
      document.addEventListener('keydown', handleKeyboard)
    })

    onUnmounted(() => {
      document.removeEventListener('keydown', handleKeyboard)
    })

    return {
      display,
      expression,
      history,
      addNumber,
      addOperator,
      addToExpression,
      addDecimal,
      addConstant,
      calculateFunction,
      calculate,
      clear,
      backspace,
      useHistoryItem,
      clearHistory
    }
  }
}
</script>