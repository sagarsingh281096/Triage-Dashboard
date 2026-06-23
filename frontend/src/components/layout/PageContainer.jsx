/**
 * PageContainer Component
 * 
 * Main container for page content with consistent layout.
 */

export const PageContainer = ({ children, title = null, subtitle = null }) => {
  return (
    <div className="flex-1 overflow-auto">
      <div className="min-h-screen bg-background">
        {/* Header section if title exists */}
        {title && (
          <div className="bg-surface border-b border-border sticky top-0 z-30">
            <div className="max-w-7xl mx-auto px-6 py-6">
              <h1 className="text-3xl font-bold text-text-primary">{title}</h1>
              {subtitle && (
                <p className="text-text-secondary mt-2">{subtitle}</p>
              )}
            </div>
          </div>
        )}

        {/* Main content */}
        <main className="max-w-7xl mx-auto px-6 py-8">
          {children}
        </main>
      </div>
    </div>
  )
}

export default PageContainer
