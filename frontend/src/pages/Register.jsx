import React, { useState } from 'react'
import API from '../services/api'
import { useNavigate } from 'react-router-dom'

export default function Register(){
  const [form, setForm] = useState({username:'', email:'', password:''})
  const navigate = useNavigate()

  const handle = e => setForm({...form, [e.target.name]: e.target.value})
  const submit = async e => {
    e.preventDefault()
    try{
      await API.post('/auth/signup', form)
      navigate('/login')
    }catch(err){
  console.log("ERROR:", err);
  console.log("RESPONSE:", err.response);

  alert(
    JSON.stringify(
      err.response?.data || err.message,
      null,
      2
    )
  );
}
  }

  return (
    <form onSubmit={submit} style={{maxWidth:480}}>
      <div className="form-group"><label>Username</label><input name="username" value={form.username} onChange={handle} /></div>
      <div className="form-group"><label>Email</label><input name="email" value={form.email} onChange={handle} /></div>
      <div className="form-group"><label>Password</label><input type="password" name="password" value={form.password} onChange={handle} /></div>
      <button type="submit">Register</button>
    </form>
  )
}
