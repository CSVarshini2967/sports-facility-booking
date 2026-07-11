const token = localStorage.getItem("token");

fetch("/bookings", {
    headers: {
        Authorization: `Bearer ${token}`
    }
})
.then(res => res.json())
.then(bookings => {

    const container = document.getElementById("bookingContainer");

    if(bookings.length === 0){

        container.innerHTML = `
            <h4>No bookings yet.</h4>
        `;

        return;
    }

    bookings.forEach(booking=>{

        container.innerHTML += `

        <div class="col-md-6 mb-4">

            <div class="card shadow">

                <div class="card-body">

                    <h5>Facility ID : ${booking.facility_id}</h5>

                    <p>
                    Date :
                    ${booking.booking_date}
                    </p>

                    <p>
                    Time :
                    ${booking.start_time}
                    -
                    ${booking.end_time}
                    </p>

                    <p>
                    Players :
                    ${booking.number_of_players}
                    </p>

                    <p>
                    Price :
                    ₹${booking.total_price}
                    </p>

                    <p>
                    Status :
                    ${booking.status}
                    </p>

                    <button
                    class="btn btn-danger"
                    onclick="cancelBooking(${booking.id})">

                    Cancel Booking

                    </button>

                </div>

            </div>

        </div>

        `;

    });

});

function cancelBooking(id){

    const token = localStorage.getItem("token");

    fetch(`/bookings/${id}`,{

        method:"DELETE",

        headers:{
            Authorization:`Bearer ${token}`
        }

    })

    .then(res=>res.json())

    .then(data=>{

        alert(data.message);

        location.reload();

    });

}