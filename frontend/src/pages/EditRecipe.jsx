import React, { useEffect, useState } from 'react'
import { useParams, useNavigate } from 'react-router-dom'
import API from '../services/api'

export default function EditRecipe() {
  const { id } = useParams()
  const navigate = useNavigate()

  const [form, setForm] = useState({
    title: '',
    ingredients: '',
    instructions: ''
  })

  useEffect(() => {
    API.get(`/recipes/${id}`).then(res => {
      setForm({
        title: res.data.title,
        ingredients: res.data.ingredients.join(', '),
        instructions: res.data.instructions
      })
    })
  }, [id])

  const handle = e => {
    setForm({
      ...form,
      [e.target.name]: e.target.value
    })
  }

  const submit = async e => {
    e.preventDefault()

    try {
      await API.put(`/recipes/${id}`, {
        title: form.title,
        ingredients: form.ingredients
          .split(',')
          .map(i => i.trim()),
        instructions: form.instructions
      })

      alert('Recipe updated successfully')
      navigate(`/recipes/${id}`)
    } catch (err) {
      alert(err.response?.data?.message || 'Update failed')
    }
  }

  return (
    <form onSubmit={submit}>
      <h2>Edit Recipe</h2>

      <input
        name="title"
        value={form.title}
        onChange={handle}
        placeholder="Title"
      />

      <br /><br />

      <textarea
        name="ingredients"
        value={form.ingredients}
        onChange={handle}
        placeholder="Ingredients"
      />

      <br /><br />

      <textarea
        name="instructions"
        value={form.instructions}
        onChange={handle}
        placeholder="Instructions"
      />

      <br /><br />

      <button type="submit">
        Update Recipe
      </button>
    </form>
  )
}