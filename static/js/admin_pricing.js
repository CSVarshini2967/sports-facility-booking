const token = localStorage.getItem("token");

let editingId = null;

loadSports();
loadRules();

function loadSports(){

fetch("/sports")

.then(res=>res.json())

.then(sports=>{

const select=document.getElementById("sportSelect");

select.innerHTML="";

sports.forEach(s=>{

select.innerHTML+=`

<option value="${s.id}">

${s.name}

</option>

`;

});

});

}

function loadRules(){

fetch("/pricing-rules")

.then(res=>res.json())

.then(rules=>{

const table=document.getElementById("pricingTable");

table.innerHTML="";

rules.forEach(rule=>{

table.innerHTML+=`

<tr>

<td>${rule.id}</td>

<td>${rule.sport_id}</td>

<td>${rule.day_type}</td>

<td>${rule.time_type}</td>

<td>${rule.start_time}</td>

<td>${rule.end_time}</td>

<td>₹${rule.price_per_hour}</td>

<td>

<button
class="btn btn-warning btn-sm"
onclick="editRule(${rule.id})">

Edit

</button>

<button
class="btn btn-danger btn-sm"
onclick="deleteRule(${rule.id})">

Delete

</button>

</td>

</tr>

`;

});

});

}

function saveRule(){

const body={

sport_id:Number(document.getElementById("sportSelect").value),

day_type:document.getElementById("dayType").value,

time_type:document.getElementById("timeType").value,

start_time:document.getElementById("startTime").value,

end_time:document.getElementById("endTime").value,

price_per_hour:Number(document.getElementById("price").value)

};

fetch(

editingId?`/pricing-rules/${editingId}`:"/pricing-rules",

{

method:editingId?"PUT":"POST",

headers:{

"Content-Type":"application/json",

Authorization:`Bearer ${token}`

},

body:JSON.stringify(body)

}

)

.then(res=>{

if(!res.ok) throw new Error("Operation Failed");

return res.json();

})

.then(()=>{

alert(editingId?"Updated":"Added");

editingId=null;

bootstrap.Modal.getInstance(

document.getElementById("pricingModal")

).hide();

loadRules();

});

}

function editRule(id){

fetch(`/pricing-rules/${id}`)

.then(res=>res.json())

.then(rule=>{

editingId=id;

document.getElementById("sportSelect").value=rule.sport_id;

document.getElementById("dayType").value=rule.day_type;

document.getElementById("timeType").value=rule.time_type;

document.getElementById("startTime").value=rule.start_time;

document.getElementById("endTime").value=rule.end_time;

document.getElementById("price").value=rule.price_per_hour;

new bootstrap.Modal(

document.getElementById("pricingModal")

).show();

});

}

function deleteRule(id){

if(!confirm("Delete Rule?")) return;

fetch(`/pricing-rules/${id}`,{

method:"DELETE",

headers:{

Authorization:`Bearer ${token}`

}

})

.then(()=>loadRules());

}