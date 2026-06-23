/**
 * AnalysisPanel Component
 * 
 * Displays AI analysis results for a message.
 * Shows summary, category, priority, and suggested reply.
 */

import { Badge } from '../common/Badge'

export const AnalysisPanel = ({ analysis }) => {
  if (!analysis) {
    return null
  }

  // Color mapping for priorities
  const priorityColors = {
    low: 'bg-blue-50 text-blue-700 border-blue-200',
    medium: 'bg-yellow-50 text-yellow-700 border-yellow-200',
    high: 'bg-orange-50 text-orange-700 border-orange-200',
    urgent: 'bg-red-50 text-red-700 border-red-200',
  }

  // Get priority color
  const priorityColor = priorityColors[analysis.priority] || priorityColors.low

  return (
    <div className="space-y-4">
      <div className="border-t border-border pt-4">
        <h3 className="text-lg font-semibold text-text-primary mb-4">AI Analysis</h3>

        {/* Summary */}
        <div className="mb-4">
          <p className="text-xs text-text-secondary mb-2 font-medium">SUMMARY</p>
          <p className="text-sm text-text-primary bg-surface-secondary p-3 rounded-lg border border-border">
            {analysis.summary}
          </p>
        </div>

        {/* Category and Priority */}
        <div className="grid grid-cols-2 gap-4 mb-4">
          <div>
            <p className="text-xs text-text-secondary mb-2 font-medium">CATEGORY</p>
            <Badge variant="primary">
              {analysis.category.charAt(0).toUpperCase() + analysis.category.slice(1)}
            </Badge>
          </div>
          <div>
            <p className="text-xs text-text-secondary mb-2 font-medium">PRIORITY</p>
            <div className={`inline-block px-3 py-1.5 rounded-lg text-sm font-medium border ${priorityColor}`}>
              {analysis.priority.charAt(0).toUpperCase() + analysis.priority.slice(1)}
            </div>
          </div>
        </div>

        {/* Suggested Reply */}
        <div>
          <p className="text-xs text-text-secondary mb-2 font-medium">SUGGESTED REPLY</p>
          <div className="bg-success/10 border border-success/30 rounded-lg p-3">
            <p className="text-sm text-text-primary">{analysis.suggested_reply}</p>
          </div>
        </div>
      </div>
    </div>
  )
}

export default AnalysisPanel
