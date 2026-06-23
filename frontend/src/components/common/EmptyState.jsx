/**
 * EmptyState Component
 * 
 * Display when no data is available.
 */

export const EmptyState = ({ title = 'No items found', description = '', icon = '📭' }) => {
  return (
    <div className="bg-surface border border-border rounded-lg p-12 text-center">
      <div className="text-4xl mb-4">{icon}</div>
      <h3 className="text-text-primary font-semibold text-lg">{title}</h3>
      {description && (
        <p className="text-text-secondary text-sm mt-2">{description}</p>
      )}
    </div>
  )
}

export default EmptyState
