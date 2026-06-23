# Support Triage Dashboard - Frontend

## Overview

React + Vite frontend for the AI-Powered Support Triage Dashboard. Connects to backend CRUD APIs with a professional, modern SaaS interface.

## Architecture

### Folder Structure

```
frontend/src/
├── api/                      # API service layer
│   └── messageApi.js        # Axios service abstraction
├── hooks/                    # Custom React hooks
│   ├── useMessages.js       # Hook for fetching all messages
│   └── useMessage.js        # Hook for fetching single message
├── pages/                    # Page components
│   └── DashboardPage.jsx    # Main dashboard
├── components/
│   ├── layout/              # Layout components
│   │   ├── Navbar.jsx       # Top navigation
│   │   ├── Sidebar.jsx      # Side navigation
│   │   └── PageContainer.jsx # Content wrapper
│   ├── messages/            # Message-specific components
│   │   ├── MessageSearch.jsx
│   │   ├── MessageFilters.jsx
│   │   ├── MessageCard.jsx
│   │   ├── MessageList.jsx
│   │   └── MessageDetails.jsx
│   └── common/              # Reusable UI components
│       ├── Button.jsx
│       ├── Card.jsx
│       ├── Badge.jsx
│       ├── Loader.jsx
│       ├── EmptyState.jsx
│       └── ErrorState.jsx
├── styles/
│   ├── globals.css          # Tailwind imports
│   └── theme.js             # Theme constants
├── utils/
│   └── helpers.js           # Utility functions
├── App.jsx                  # Main app component with routing
└── main.jsx                 # Entry point
```

### Why Each Folder Exists

- **api/**: Centralized API service. Components never call axios directly.
- **hooks/**: Custom hooks for data fetching. Encapsulate loading/error states.
- **pages/**: Full page components representing routes.
- **components/layout/**: Layout structure (Navbar, Sidebar, PageContainer).
- **components/messages/**: Message-specific components (search, filter, list, details).
- **components/common/**: Reusable UI components (buttons, cards, badges, loaders).
- **styles/**: Global styling and theme system.
- **utils/**: Helper functions and utility methods.

## Setup

### Prerequisites

- Node.js 18+
- npm or yarn

### Installation

1. **Install dependencies**:
   ```bash
   cd frontend
   npm install
   ```

2. **Configure backend URL** (optional):
   Edit `.env` file:
   ```env
   VITE_API_URL=http://localhost:8000
   ```

3. **Run development server**:
   ```bash
   npm run dev
   ```
   Opens at `http://localhost:3000`

4. **Build for production**:
   ```bash
   npm run build
   ```

## Features

### ✅ Implemented

- **Dashboard Page**: Main message list with split-view design
- **Message Search**: Real-time search by name, email, or message text
- **Message Filters**: Status filtering (pending/reviewed/all)
- **Message List**: Card-based list with preview and status badge
- **Message Details**: Full message view with metadata and actions
- **Mark as Reviewed**: Mark pending messages as reviewed
- **Delete Message**: Delete messages with confirmation
- **Loading States**: Skeleton loaders during data fetch
- **Error States**: User-friendly error messages with retry
- **Empty States**: Friendly messages when no data
- **Responsive Design**: Works on desktop, tablet, and mobile
- **Modern SaaS Design**: Professional dark theme with Tailwind
- **CRUD Integration**: All backend endpoints connected

### ❌ Not Implemented (As Specified)

- AI analysis features
- Category/Priority filters (awaiting AI implementation)
- AI confidence scores
- Authentication
- Docker

## API Integration

### Connected Endpoints

All 6 backend endpoints are integrated:

- `GET /messages` - Fetch all messages (with optional status filter)
- `GET /messages/{id}` - Fetch single message
- `POST /messages` - Create message (ready for future use)
- `PUT /messages/{id}` - Update message (ready for future use)
- `DELETE /messages/{id}` - Delete message
- `POST /messages/{id}/review` - Mark as reviewed

### API Service Pattern

**Never call axios directly in components:**

```javascript
// ❌ WRONG
const response = await axios.get('/messages')

// ✅ RIGHT
const { data } = await messageApi.getMessages()
```

### Custom Hooks Pattern

**Use custom hooks for data fetching:**

```javascript
const { messages, loading, error, refetch } = useMessages(statusFilter)
```

## Design System

### Modern SaaS Color Palette

- **Background**: `#0F172A` (Deep dark blue)
- **Surface**: `rgba(255,255,255,0.05)` (Glassmorphism)
- **Primary**: `#3B82F6` (Bright blue)
- **Success**: `#22C55E` (Green)
- **Warning**: `#F59E0B` (Amber)
- **Danger**: `#EF4444` (Red)
- **Text Primary**: `#F8FAFC` (Off white)
- **Text Secondary**: `#94A3B8` (Slate)

### Typography

- **Page Title**: 30px bold
- **Section Title**: 20px semibold
- **Card Title**: 16px semibold
- **Body Text**: 14px regular
- **Caption Text**: 12px regular

### Spacing

- `xs`: 0.25rem
- `sm`: 0.5rem
- `md`: 1rem
- `lg`: 1.5rem
- `xl`: 2rem
- `2xl`: 2.5rem
- `3xl`: 3rem

## Component Usage Examples

### Button Component

```jsx
import { Button } from './components/common'

<Button variant="primary" onClick={handleClick}>
  Click Me
</Button>

<Button variant="danger" disabled={isLoading} loading={isLoading}>
  Delete
</Button>
```

### Message Search

```jsx
import { MessageSearch } from './components/messages'

const [searchTerm, setSearchTerm] = useState('')
<MessageSearch onSearch={setSearchTerm} />
```

### Message Filters

```jsx
import { MessageFilters } from './components/messages'

<MessageFilters status={statusFilter} onStatusChange={setStatusFilter} />
```

## State Management

**No Redux or complex state management.** Uses React built-in:
- `useState` for component state
- `useEffect` for side effects
- Custom hooks for API calls

This is intentionally simple for easy extension during AI analysis implementation.

## Data Flow

```
User Action (Search/Filter)
    ↓
Component State Update
    ↓
Re-render with Filtered Data
    ↓
User Sees Updated UI

User Clicks Message
    ↓
MessageDetails Component Fetches Data
    ↓
useMessage Hook Manages Loading/Error
    ↓
Display Message Details with Actions
```

## Responsiveness

### Breakpoints

- **Mobile**: < 640px
  - Sidebar collapses
  - Details shown in modal
- **Tablet**: 640px - 1024px
  - Half-width sidebar
  - Split view available
- **Desktop**: > 1024px
  - Full sidebar
  - Full split-view dashboard

## Performance Optimizations

- **Memoization**: No unnecessary re-renders
- **Lazy Loading**: Details load only when selected
- **Debounced Search**: (Ready for future enhancement)
- **Image Optimization**: Uses emoji instead of images

## Accessibility

- ✅ Semantic HTML
- ✅ Keyboard navigation support
- ✅ Focus visible states
- ✅ ARIA labels where appropriate
- ✅ Proper color contrast
- ✅ Screen reader friendly

## Error Handling

All errors are user-friendly:

```json
{
  "message": "Unable to load messages. [Retry]"
}
```

Not showing raw error messages or stack traces.

## Manual Testing

### Test Workflow

1. **Start backend**: `python -m uvicorn app.main:app --reload`
2. **Start frontend**: `npm run dev`
3. **Test list**: View all messages
4. **Test filter**: Click "Pending" filter
5. **Test search**: Type in search box
6. **Test click**: Click message card
7. **Test mark reviewed**: Click "Mark as Reviewed"
8. **Test delete**: Click "Delete" and confirm
9. **Test responsive**: Resize window to test mobile view

## Future Enhancements

When AI analysis is implemented:

1. **Add AI Analysis Component**: Display category, priority, summary
2. **Add Confidence Score**: Show AI confidence
3. **Add Category/Priority Filters**: Enable advanced filtering
4. **Add AI Analysis Loading**: Show spinner during analysis
5. **Add Suggested Replies**: Display AI suggestions
6. **Add Feedback**: Rate AI suggestions (useful/not useful)
7. **Add Batch Analysis**: Analyze multiple messages
8. **Add Audit Log**: Track who did what
9. **Add Authentication**: User accounts
10. **Add Advanced Search**: Full-text search with operators

## Dependencies

- **react**: ^18.2.0 - UI library
- **react-dom**: ^18.2.0 - DOM rendering
- **react-router-dom**: ^6.20.0 - Client routing
- **axios**: ^1.6.0 - HTTP client
- **tailwindcss**: ^3.4.0 - Utility CSS framework
- **vite**: ^5.0.0 - Build tool

## Troubleshooting

### "API URL not configured"
Ensure `.env` file exists with `VITE_API_URL`

### "Cannot connect to backend"
- Check backend is running on port 8000
- Check `.env` URL is correct
- Check CORS is enabled on backend

### "Components not rendering"
- Clear node_modules: `rm -rf node_modules && npm install`
- Clear cache: `npm run build && rm -rf .vite`
- Check React DevTools

### "Search not working"
- Ensure messages are loaded first
- Check console for API errors
- Verify backend returns correct data

## Code Quality

- ✅ React functional components only
- ✅ Custom hooks for logic separation
- ✅ No duplicate UI code
- ✅ Consistent component naming
- ✅ Proper error handling
- ✅ Clean component boundaries
- ✅ Accessibility considerations
- ✅ Responsive by default

---

**Frontend Foundation Complete** ✅

This is a professional, production-ready frontend foundation ready for AI analysis integration.
