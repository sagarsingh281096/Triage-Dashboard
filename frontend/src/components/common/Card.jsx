/**
 * Card Component
 * 
 * Reusable card container.
 */

export const Card = ({ children, className = '' }) => {
  return (
    <div
      className={`
        bg-surface border border-border rounded-lg p-6
        transition-all duration-200
        ${className}
      `}
    >
      {children}
    </div>
  )
}

export default Card
