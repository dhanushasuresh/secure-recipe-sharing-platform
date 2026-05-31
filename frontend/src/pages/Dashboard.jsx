import React, { useEffect, useState } from 'react'
import API from '../services/api'
import { Link } from 'react-router-dom'

export default function Dashboard(){
  const [recipes, setRecipes] = useState([])

  useEffect(()=>{
    API.get('/recipes').then(r=>setRecipes(r.data)).catch(()=>{})
  },[])

  return (
    <div>
      <h2>Recipes</h2>
      <div className="grid">
        {recipes.map(r=> (
          <div className="card" key={r.id}>
            <img src={r.image_url} alt="thumb" />
            <div>
              <h3><Link to={`/recipes/${r.id}`}>{r.title}</Link></h3>
              <p>{r.ingredients?.length || 0} ingredients</p>
            </div>
          </div>
        ))}
      </div>
    </div>
  )
}
