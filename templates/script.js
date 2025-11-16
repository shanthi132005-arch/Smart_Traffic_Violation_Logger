document.getElementById('violationForm').addEventListener('submit', function(e) {
    e.preventDefault();

    let vehicleNumber = document.getElementById('vehicleNumber').value;
    let violationType = document.getElementById('violationType').value;
    let fineAmount = document.getElementById('fineAmount').value;

    fetch('/addViolation', {
        method: 'POST',
        headers: { 'Content-Type': 'application/json' },
        body: JSON.stringify({ vehicleNumber, violationType, fineAmount })
    })
    .then(res => res.json())
    .then(data => {
        alert(data.message);
        loadViolations();
        document.getElementById('violationForm').reset();
    });
});

function loadViolations() {
    fetch('/getViolations')
    .then(res => res.json())
    .then(data => {
        let tableBody = document.getElementById('violationTableBody');
        tableBody.innerHTML = "";

        data.forEach(row => {
            let tr = document.createElement("tr");
            tr.innerHTML = `
                <td>${row.id}</td>
                <td>${row.vehicleNumber}</td>
                <td>${row.violationType}</td>
                <td>₹ ${row.fineAmount}</td>
            `;
            tableBody.appendChild(tr);
        });
    });
}

loadViolations();
