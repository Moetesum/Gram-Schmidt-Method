function generateInputs() {
    let numVectors = parseInt(document.getElementById("numVectors").value);
    let dimension = parseInt(document.getElementById("dimension").value);
    let container = document.getElementById("vectorInputs");
    container.innerHTML = "";

    if (isNaN(numVectors) || numVectors < 2 || isNaN(dimension) || dimension < 1) {
        alert("Please enter valid numbers for vectors and dimension.");
        return;
    }

    for (let i = 0; i < numVectors; i++) {
        let div = document.createElement("div");
        div.innerHTML = `<strong>Vector ${i + 1}:</strong> `;
        for (let j = 0; j < dimension; j++) {
            div.innerHTML += `<input type="number" id="v${i}_${j}" value="0" step="0.01"> `;
        }
        container.appendChild(div);
    }
}

function calculateOrthogonalVectors() {
    let numVectors = parseInt(document.getElementById("numVectors").value);
    let dimension = parseInt(document.getElementById("dimension").value);
    let vectors = [];

    for (let i = 0; i < numVectors; i++) {
        let vector = [];
        for (let j = 0; j < dimension; j++) {
            let value = parseFloat(document.getElementById(`v${i}_${j}`).value);
            if (isNaN(value)) {
                alert("Please enter valid numbers for all vector components.");
                return;
            }
            vector.push(value);
        }
        vectors.push(vector);
    }

    let orthogonalVectors = gramSchmidt(vectors);
    let resultDiv = document.getElementById("result");
    resultDiv.innerHTML = "";

    orthogonalVectors.forEach((vec, i) => {
        resultDiv.innerHTML += `<p><strong>U${i + 1}:</strong> [${vec.map(v => v.toFixed(2)).join(", ")}]</p>`;
    });
}

function resetForm() {
    document.getElementById("numVectors").value = "2";
    document.getElementById("dimension").value = "2";
    document.getElementById("vectorInputs").innerHTML = "";
    document.getElementById("result").innerHTML = "";
}

function gramSchmidt(vectors) {
    let orthogonalVectors = [];

    for (let i = 0; i < vectors.length; i++) {
        let orthogonal = [...vectors[i]];
        for (let j = 0; j < orthogonalVectors.length; j++) {
            let projection = project(vectors[i], orthogonalVectors[j]);
            for (let k = 0; k < orthogonal.length; k++) {
                orthogonal[k] -= projection[k];
            }
        }
        orthogonalVectors.push(orthogonal);
    }
    return orthogonalVectors;
}

function project(v, u) {
    let dotProduct = v.reduce((sum, val, i) => sum + val * u[i], 0);
    let normSquared = u.reduce((sum, val) => sum + val * val, 0);
    return u.map(val => (dotProduct / normSquared) * val);
}