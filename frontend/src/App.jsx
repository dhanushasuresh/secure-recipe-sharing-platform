import React, { useContext } from 'react'
import { Routes, Route, Link, Navigate } from 'react-router-dom'
import Register from './pages/Register'
import Login from './pages/Login'
import Dashboard from './pages/Dashboard'
import RecipeDetail from './pages/RecipeDetail'
import CreateRecipe from './pages/CreateRecipe'
import EditRecipe from './pages/EditRecipe'
import { AuthContext } from './context/AuthContext'

const Protected = ({ children }) => {
  const { token } = useContext(AuthContext)
  if (!token) return <Navigate to="/login" replace />
  return children
}

export default function App() {
  const { token, logout } = useContext(AuthContext)

  return (
    <div>
      <nav style={{ padding: 12, background: '#fafafa', borderBottom: '1px solid #eee' }}>
        <Link to="/">Home</Link> |{" "}

        {!token ? (
          <>
            <Link to="/login">Login</Link> |{" "}
            <Link to="/register">Register</Link>
          </>
        ) : (
          <>
            <Link to="/create">Create Recipe</Link> |{" "}
            <button onClick={logout}>Logout</button>
          </>
        )}
      </nav>

      <div className="container">
        <Routes>
          <Route path="/" element={<Dashboard />} />
          <Route path="/register" element={<Register />} />
          <Route path="/login" element={<Login />} />
          <Route path="/recipes/:id" element={<RecipeDetail />} />
          <Route
            path="/create"
            element={
              <Protected>
                <CreateRecipe />
              </Protected>
            }
          />
          <Route
            path="/edit/:id"
            element={
              <Protected>
                <EditRecipe />
              </Protected>
            }
          />
        </Routes>
      </div>
    </div>
  )
}

