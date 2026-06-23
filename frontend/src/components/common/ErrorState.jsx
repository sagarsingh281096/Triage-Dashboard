/**
 * ErrorState Component
 * 
 * Display when an error occurs.
 */

import { Button } from './Button'

export const ErrorState = ({ title = 'Something went wrong', description = '', onRetry }) => {
  return (
    <div className="bg-danger/10 border border-danger/30 rounded-lg p-12 text-center">
      <div className="text-4xl mb-4">⚠️</div>
      <h3 className="text-danger font-semibold text-lg">{title}</h3>
      {description && (
        <p className="text-danger/70 text-sm mt-2">{description}</p>
      )}
      {onRetry && (
        <Button onClick={onRetry} variant="danger" className="mt-4">
          Retry
        </Button>
      )}
    </div>
  )
}

export default ErrorState
