const token = localStorage.getItem("token");

fetch("/sports", {
    headers: {
        Authorization: `Bearer ${token}`
    }
})
.then(res => res.json())
.then(sports => {

    const container = document.getElementById("sportsContainer");

    sports.forEach(sport => {

        container.innerHTML += `
        <div class="col-md-4 mb-4">

            <div class="card shadow">

                <div class="card-body">

                    <h4>${sport.name}</h4>

                    <p>${sport.description}</p>

                    <a href="/facilities-page?sport_id=${sport.id}"
                        class="btn btn-primary">
                            View Facilities
                    </a>

                </div>

            </div>

        </div>
        `;

    });

});

function viewFacilities(sportId) {
    window.location.href = `/facilities-page?sport_id=${sportId}`;
}