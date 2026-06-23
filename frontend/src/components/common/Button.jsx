/**
 * Button Component
 * 
 * Reusable button with variants and states.
 */

export const Button = ({
  children,
  onClick,
  variant = 'primary',
  disabled = false,
  loading = false,
  type = 'button',
  className = '',
}) => {
  const variants = {
    primary: 'bg-primary text-white hover:bg-primary-600 disabled:bg-primary/50',
    secondary: 'bg-surface text-text-primary hover:bg-surface-light border border-border disabled:opacity-50',
    danger: 'bg-danger text-white hover:bg-red-600 disabled:bg-danger/50',
    success: 'bg-success text-white hover:bg-green-600 disabled:bg-success/50',
  }

  return (
    <button
      type={type}
      onClick={onClick}
      disabled={disabled || loading}
      className={`
        px-4 py-2 rounded-lg font-medium text-sm
        transition-all duration-200
        flex items-center justify-center space-x-2
        focus:outline-none focus:ring-2 focus:ring-offset-2 focus:ring-primary
        ${variants[variant]}
        ${disabled ? 'cursor-not-allowed' : 'cursor-pointer'}
        ${className}
      `}
    >
      {loading && <span className="animate-spin">⏳</span>}
      <span>{children}</span>
    </button>
  )
}

export default Button
