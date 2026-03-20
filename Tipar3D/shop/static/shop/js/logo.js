document.addEventListener("DOMContentLoaded", () => {

const layers = gsap.utils.toArray("#vaza rect")

gsap.set(layers,{
scaleX:0,
opacity:0,
transformOrigin:"left"
})

gsap.set("#extruder",{x:0})
gsap.set("#y-axis",{y:270})

const tl = gsap.timeline({
repeat:-1
})

const center = 502
const speed = 120   // mai mic = mai lent

layers.forEach((layer,i)=>{

const x = parseFloat(layer.getAttribute("x"))
const width = parseFloat(layer.getAttribute("width"))
const y = parseFloat(layer.getAttribute("y"))

const start = x - center
const end = x + width - center

const duration = width / speed

tl.to("#y-axis",{
y:270 - (656 - y),
duration:0.25
})

.to("#extruder",{
x:end,
duration:duration,
ease:"none"
})

.to(layer,{
scaleX:1,
opacity:1,
duration:duration
},"<")

.to("#extruder",{
x:start,
duration:duration,
ease:"none"
})

})
/* extruder merge la centru */

tl.to("#extruder",{
x:0,
duration:0.6
})
tl.to({}, {duration:4})

/* reset */

tl.to("#vaza rect",{
opacity:0,
scaleX:0,
duration:0.3
})

tl.to("#y-axis",{y:270})

})