const token = localStorage.getItem("token");

function loadBookings() {

    fetch("/bookings", {

        headers: {
            Authorization: `Bearer ${token}`
        }

    })

    .then(res => {

        if (!res.ok) {
            throw new Error("Failed to load bookings");
        }

        return res.json();

    })

    .then(bookings => {

        const table = document.getElementById("bookingsTable");

        table.innerHTML = "";

        bookings.forEach(booking => {

            table.innerHTML += `
            <tr>

                <td>${booking.id}</td>

                <td>${booking.user_id}</td>

                <td>${booking.facility_id}</td>

                <td>${booking.booking_date}</td>

                <td>${booking.start_time} - ${booking.end_time}</td>

                <td>${booking.number_of_players}</td>

                <td>${booking.status}</td>

                <td>₹${booking.total_price}</td>

                <td>

                    <button
                        class="btn btn-danger btn-sm"
                        onclick="cancelBooking(${booking.id})">

                        Cancel

                    </button>

                </td>

            </tr>
            `;

        });

    })

    .catch(err => alert(err.message));

}

loadBookings();


function cancelBooking(id) {

    if (!confirm("Cancel this booking?")) {
        return;
    }

    fetch(`/bookings/${id}`, {

        method: "DELETE",

        headers: {
            Authorization: `Bearer ${token}`
        }

    })

    .then(res => {

        if (!res.ok) {
            throw new Error("Unable to cancel booking");
        }

        return res.json();

    })

    .then(data => {

        alert(data.message);

        loadBookings();

    })

    .catch(err => alert(err.message));

}