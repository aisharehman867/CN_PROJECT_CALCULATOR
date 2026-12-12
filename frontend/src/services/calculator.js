import { evaluate, format } from 'mathjs'

export function calculateExpression(expression, angleMode = 'DEG') {
  try {
    const factor = angleMode === 'DEG' ? Math.PI / 180 : 1

    const scope = {
      sin: (x) => Math.sin(x * factor),
      cos: (x) => Math.cos(x * factor),
      tan: (x) => Math.tan(x * factor),

      asin: (x) => {
        const answer = Math.asin(x)
        return angleMode === 'DEG' ? answer * 180 / Math.PI : answer
      },

      acos: (x) => {
        const answer = Math.acos(x)
        return angleMode === 'DEG' ? answer * 180 / Math.PI : answer
      },

      atan: (x) => {
        const answer = Math.atan(x)
        return angleMode === 'DEG' ? answer * 180 / Math.PI : answer
      },

      percent: (x) => x / 100
    }

    const result = evaluate(expression, scope)

    if (typeof result !== 'number' || !Number.isFinite(result)) {
      throw new Error('Invalid calculation')
    }

    return format(result, { precision: 12 })

  } catch (error) {
    throw new Error('Invalid mathematical expression')
  }
}

