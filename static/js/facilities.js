const params = new URLSearchParams(window.location.search);
const sportId = params.get("sport_id");

fetch(`/facilities?sport_id=${sportId}`)
.then(response => response.json())
.then(facilities => {

    const container = document.getElementById("facilityContainer");

    if (facilities.length === 0) {

        container.innerHTML = `
            <div class="alert alert-warning">
                No facilities available for this sport.
            </div>
        `;

        return;
    }

    facilities.forEach(facility => {

        container.innerHTML += `

        <div class="col-md-4 mb-4">

            <div class="card shadow h-100">

                <div class="card-body">

                    <h4>${facility.name}</h4>

                    <p>${facility.description || "No description available."}</p>

                    <p>
                        <strong>Capacity:</strong>
                        ${facility.capacity} players
                    </p>

                    <button
                        class="btn btn-success"
                        onclick="bookFacility(${facility.id})">

                        Book Now

                    </button>

                </div>

            </div>

        </div>

        `;

    });

});

function bookFacility(id) {

    window.location.href = `/booking-page?facility_id=${id}`;

}