const express = require('express');
const app = express();
app.disable('x-powered-by');
app.use(express.json({limit:'10kb'}));
app.use(express.static('public'));
app.get('/health', (req,res)=>res.json({status:'ok'}));
app.post('/process', async (req,res)=>{
  try {
    const upstream = await fetch(`${process.env.BACKEND_URL || 'http://localhost:5000'}/process`, {
      method:'POST', headers:{'Content-Type':'application/json'},
      body:JSON.stringify(req.body), signal:AbortSignal.timeout(5000)
    });
    res.status(upstream.status).json(await upstream.json());
  } catch { res.status(502).json({error:'Backend unavailable. Please try again.'}); }
});
app.use((err,req,res,next)=>res.status(400).json({error:'Invalid request body'}));
app.listen(3000,'0.0.0.0',()=>console.log('Frontend listening on port 3000'));
