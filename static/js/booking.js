const params = new URLSearchParams(window.location.search);
const facilityId = params.get("facility_id");
console.log("BOOKING JS LOADED");
document.getElementById("bookingForm").addEventListener("submit", async (e) => {

    e.preventDefault();

    const token = localStorage.getItem("token");

    const response = await fetch("/bookings/", {

        method: "POST",

        headers: {

            "Content-Type": "application/json",
            Authorization: `Bearer ${token}`

        },

        body: JSON.stringify({

            facility_id: Number(facilityId),

            booking_date: document.getElementById("bookingDate").value,

            start_time: document.getElementById("startTime").value,

            end_time: document.getElementById("endTime").value,

            number_of_players: Number(document.getElementById("players").value),

            notes: document.getElementById("notes").value

        })

    });

    const data = await response.json();

    if(response.ok){

        alert("Booking Successful!");

        window.location.href="/bookings-page";

    }else{

        alert(data.detail);

    }

});