import React, { useEffect, useState, useContext } from 'react'
import { useParams, useNavigate } from 'react-router-dom'
import API from '../services/api'
import { AuthContext } from '../context/AuthContext'

export default function RecipeDetail() {
  const { id } = useParams()
  const navigate = useNavigate()
  const { token } = useContext(AuthContext)

  const [recipe, setRecipe] = useState(null)

  useEffect(() => {
    API.get(`/recipes/${id}`)
      .then(r => setRecipe(r.data))
      .catch(() => {})
  }, [id])

  if (!recipe) return <div>Loading...</div>

  return (
    <div>
      <h2>{recipe.title}</h2>

      <img
        src={recipe.image_url}
        alt="thumb"
        style={{ maxWidth: 480 }}
      />

      <h4>Ingredients</h4>

      <ul>
        {recipe.ingredients.map((it, idx) => (
          <li key={idx}>{it}</li>
        ))}
      </ul>

      <h4>Instructions</h4>

      <p style={{ whiteSpace: 'pre-wrap' }}>
        {recipe.instructions}
      </p>

      {token && (
        <button
          onClick={() => navigate(`/edit/${id}`)}
        >
          Edit Recipe
        </button>
      )}
    </div>
  )
}