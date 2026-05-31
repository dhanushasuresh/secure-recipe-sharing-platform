import React, { useState, useContext } from 'react'
import API from '../services/api'
import { useNavigate } from 'react-router-dom'
import { AuthContext } from '../context/AuthContext'

export default function Login(){
  const [form, setForm] = useState({username:'', password:''})
  const { login } = useContext(AuthContext)
  const navigate = useNavigate()

  const handle = e => setForm({...form, [e.target.name]: e.target.value})
  const submit = async e => {
    e.preventDefault()
    try{
      const res = await API.post('/auth/token', form)
      login(res.data.access_token)
      navigate('/')
    }catch(err){
      alert(err.response?.data?.message || 'Login failed')
    }
  }

  return (
    <form onSubmit={submit} style={{maxWidth:480}}>
      <div className="form-group"><label>Username</label><input name="username" value={form.username} onChange={handle} /></div>
      <div className="form-group"><label>Password</label><input type="password" name="password" value={form.password} onChange={handle} /></div>
      <button type="submit">Login</button>
    </form>
  )
}
