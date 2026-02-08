# Todo Application Frontend

This is the frontend for the Todo application built with Next.js 14, TypeScript, Tailwind CSS, and other modern technologies.

## Features

- User authentication (login/signup)
- Todo management (create, read, update, delete)
- Responsive design with mobile support
- Dark mode support
- Type-safe with TypeScript
- Modern UI with reusable components

## Tech Stack

- Next.js 14 (App Router)
- TypeScript
- Tailwind CSS
- Axios for API calls
- React Context for state management

## Getting Started

### Prerequisites

- Node.js 18+
- A running backend server (see backend directory)

### Installation

1. Install dependencies:
```bash
npm install
```

2. Create a `.env.local` file in the root of the frontend directory:
```bash
NEXT_PUBLIC_API_URL=http://localhost:8000
```

3. Run the development server:
```bash
npm run dev
```

4. Open [http://localhost:3000](http://localhost:3000) in your browser.

## Project Structure

```
frontend/
├── app/                 # Next.js 14 App Router pages
│   ├── layout.tsx       # Root layout with auth provider
│   ├── page.tsx         # Main dashboard page
│   ├── login/page.tsx   # Login page
│   ├── signup/page.tsx  # Signup page
│   └── globals.css      # Global styles
├── components/          # Reusable UI components
│   ├── ui/              # Base UI components (Card, Button, etc.)
│   └── Navbar.tsx       # Navigation component
├── context/             # React Context providers
│   └── AuthContext.tsx  # Authentication context
├── lib/                 # Utility functions and services
│   └── api.ts           # API service layer
├── types/               # TypeScript type definitions
│   └── index.ts         # Type definitions
└── utils/               # Utility functions
    └── errorHandler.ts  # Error handling utilities
```

## Environment Variables

- `NEXT_PUBLIC_API_URL`: The URL of the backend API server (defaults to http://localhost:8000)

## Available Scripts

- `npm run dev`: Starts the development server
- `npm run build`: Builds the application for production
- `npm run start`: Starts the production server
- `npm run lint`: Runs the linter

## API Integration

The application communicates with the backend API through the service layer in `lib/api.ts`. All authenticated requests automatically include the JWT token stored in localStorage.

## Components

The UI components follow a modular design pattern:

- `Card`: Container for grouping related content
- `Button`: Interactive element for user actions
- `Input`: Form input field
- `Label`: Associated label for form inputs
- `LoadingSpinner`: Visual indicator for loading states
- `Dialog`: Modal overlay for important confirmations

## Authentication Flow

1. Users can sign up or log in via the respective pages
2. Upon successful authentication, a JWT token is stored in localStorage
3. The token is automatically included in all subsequent API requests
4. The AuthContext manages the user session and provides authentication state
5. Protected routes redirect unauthenticated users to the login page

## Contributing

1. Fork the repository
2. Create a feature branch (`git checkout -b feature/amazing-feature`)
3. Commit your changes (`git commit -m 'Add some amazing feature'`)
4. Push to the branch (`git push origin feature/amazing-feature`)
5. Open a Pull Request