const BASE_URL = "http://127.0.0.1:8000";

window.onload = function () {
    loadAPIS();
}

function loadAPIS() {
    const container = document.getElementById("apis-container");

    fetch(`${BASE_URL}/apis`)
    .then(function(res){
        return res.json();
    })
    .then(function(apis){

        if (apis.length === 0)
        {
            container.innerHTML = "<p>No APIs found.</p>";
            return;
        }

        container.innerHTML = "";

        apis.forEach(function(api){

            const card = document.createElement("div");

            card.classList.add("api-card");

            card.id = `card-${api.id}`;

            // Variables that will change depending on whether the API is active
            let badgeClass;
            let badgeText;
            let buttonText;

            if (api.is_active)
            {
                badgeClass = "badge-active";
                badgeText = "Active";
                buttonText = "Deactivate";
            }
            else
            {
                badgeClass = "badge-inactive";
                badgeText = "Inactive";
                buttonText = "Activate";
            }

            card.innerHTML = `
            <div class= "card-top"> 
                <div class="info">
                    <h3>${api.name}</h3>
                    <p>${api.url}</p>
                </div>

                <div class="actions">

                    <span class="${badgeClass}">
                        ${badgeText}
                    </span>

                    <button class="btn-stats" onclick="toggleStats(${api.id})">
                        Stats
                    </button>

                    <button class="btn-toggle" onclick="toggleStatus(${api.id},${api.is_active})">
                        ${buttonText}
                    </button>

                </div>
            </div>
            `;

            const statsBox = document.createElement("div");
            statsBox.className = "stats-box";
            statsBox.id = `stats-${api.id}`;

            card.appendChild(statsBox);

            container.appendChild(card);

        });

    });

}

function addAPI() {
    const name = document.getElementById("api-name").value.trim();
    const url = document.getElementById("api-url").value.trim();

    if (!name || !url){
        alert("Please fill in both fields.");
        return;
    }

    fetch(`${BASE_URL}/apis`, {
        method: "POST",
        headers: {
            "Content-Type": "application/json"
        },
        body: JSON.stringify({
            name: name,
            url: url
        })
    })
    .then(function(){
        document.getElementById("api-name").value = "";
        document.getElementById("api-url").value = "";

        loadAPIS();
    });
}

function toggleStatus(id, currentStatus) {

    fetch(`${BASE_URL}/apis/${id}/status`, {
        method: "PATCH",
        headers: {
            "Content-Type": "application/json"
        },
        body: JSON.stringify({
            is_active: !currentStatus
        })
    })
    .then(function(){
        loadAPIS();
    });

}

function toggleStats(id) {
    const statsBox = document.getElementById(`stats-${id}`);

    if (statsBox.style.display === "block") 
    {
        
        statsBox.style.display = "none";

        return; 
    }
    fetch(`${BASE_URL}/apis/${id}/stats`)
    .then(function(res){
        return res.json(); 
    })
    .then(function(stats){
        statsBox.innerHTML = `
            <h4>Stats</h4>
            <p>Total Checks: ${stats.total_checks}</p>
            <p>Successful Checks: ${stats.successful_checks}</p>
            <p>Uptime Percentage: ${stats.uptime_percentage}%</p>
            <p>Average Response Time: ${stats.average_response_time}ms</p>
        `;
        statsBox.style.display = "block";
    })
}



