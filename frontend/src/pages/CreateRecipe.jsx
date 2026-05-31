import React, { useState } from 'react'
import API from '../services/api'
import { useNavigate } from 'react-router-dom'

export default function CreateRecipe(){
  const [form, setForm] = useState({title:'', ingredients:'', instructions:''})
  const navigate = useNavigate()

  const handle = e => setForm({...form, [e.target.name]: e.target.value})
  const submit = async e => {
    e.preventDefault()
    // split ingredients by comma
    const payload = {
      title: form.title,
      ingredients: form.ingredients.split(',').map(s=>s.trim()).filter(Boolean),
      instructions: form.instructions,
    }
    try{
      await API.post('/recipes', payload)
      navigate('/')
    }catch(err){
      alert(err.response?.data?.message || 'Error')
    }
  }

  return (
    <form onSubmit={submit} style={{maxWidth:720}}>
      <div className="form-group"><label>Title</label><input name="title" value={form.title} onChange={handle} /></div>
      <div className="form-group"><label>Ingredients (comma separated)</label><input name="ingredients" value={form.ingredients} onChange={handle} /></div>
      <div className="form-group"><label>Instructions</label><textarea name="instructions" value={form.instructions} onChange={handle} rows={8} /></div>
      <button type="submit">Create</button>
    </form>
  )
}
