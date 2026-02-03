document.getElementById("cibilForm").addEventListener("submit", function(event) {
  event.preventDefault(); // Prevent form submission

  // Get input values
  var currentScore = parseInt(document.getElementById("currentScore").value);
  var outstanding = parseInt(document.getElementById("outstanding").value);
  var creditLimit = parseInt(document.getElementById("creditLimit").value);
  var enquiries = parseInt(document.getElementById("enquiries").value);

 function calculateCibilScore(outstanding, creditLimit, currentScore, enquiries) 
{
  // Calculate credit utilization ratio
  const utilizationRatio = (outstanding / creditLimit)*100;

  // Calculate CIBIL score based on credit utilization ratio and other factors
  let cibilScore = currentScore;

  if (utilizationRatio > 50) {
    cibilScore -= 50;
  } else if (utilizationRatio > 30) {
    cibilScore += 30;
  } else if (utilizationRatio > 10) {
    cibilScore += 10;
  }

  // Penalize for the number of enquiries
  

  if (enquiries > 5) {
    cibilScore -= 50;
  } else if (enquiries > 3) {
    cibilScore -= 30;
  } 
  else if (enquiries > 1) {
    cibilScore -= 10;
  }
  else if (enquiries = 0) {
    cibilScore += 10;
  }

  // Ensure the CIBIL score is within the range of 300 to 900
  cibilScore = Math.max(300, Math.min(900, cibilScore));

  return cibilScore;
}

const cibilScore = calculateCibilScore(outstanding, creditLimit, currentScore, enquiries);
  

  // Display the predicted score
  document.getElementById("prediction").textContent = "Predicted CIBIL Score: " + cibilScore;
});



  