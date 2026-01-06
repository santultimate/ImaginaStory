// Système de logging conditionnel (seulement en développement)
const isDev = import.meta.env.DEV || import.meta.env.MODE === 'development'

const logger = {
  log: (...args) => {
    if (isDev) {
      console.log(...args)
    }
  },
  error: (...args) => {
    if (isDev) {
      console.error(...args)
    }
  },
  warn: (...args) => {
    if (isDev) {
      console.warn(...args)
    }
  },
  info: (...args) => {
    if (isDev) {
      console.info(...args)
    }
  }
}

export default logger
export { logger }
