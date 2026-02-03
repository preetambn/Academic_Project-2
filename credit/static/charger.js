document.getElementById("spendingsForm").addEventListener("submit", function(event) {
  event.preventDefault(); // Prevent form submission

  // Get credit card spendings input value
  var spendings = parseInt(document.getElementById("spendings").value);
  var limit = parseInt(document.getElementById("limit").value);
  var enq = parseInt(document.getElementById("enq").value);
  var payment = parseInt(document.getElementById("payment").value);
  var oldcc = parseInt(document.getElementById("oldcc").value);


  // Perform calculations or provide tips to improve CIBIL score here
  var tips = "";

  var spends=0;

spends = (spendings/limit)*100;

  if (spends > 60) {
    tips = "tip-1:Try to reduce your credit card spendings to improve your CIBIL score. Use Only 30%-40% of your credit limit.";
  } 
  else {
    tips = "tip-1:Good job! Your credit card spendings are within a healthy range Keep The Same , use Only 30%-40% of your credit limit.";
  }

  if (enq>=2) 
  {
    tips1="tip-2:Try to reduce your enquiries towards the credit cards and loans to improve your CIBIL score by 10-20 points."
  }
  else
  {
    tips1="tip-2:Good job! Your credit card or loan enquiries are within a healthy range Keep The Same , make less than 2 enquiries per month."
  }

  if (payment<=2) 
  {
     tips2="tip-3:You have to maintain the on time payments or pay Bill Before the due date "
  }
  else
  {
    tips2="tip-3:To Maintain the Good Cibil Score you have to make payments on time or Before the due date to increase your cibil points by 5 every month"
  }

  if (oldcc==1) 
  {
    tips4="tip-5: Don't Close Your Credit Cards earlier than they expire to improve score."
  }
  else
  {
    tips4="tip-5: Maintain the same credit Card until it Get Expired."
  }
  tips5="tip-6: Maintain The age of your credit transactions"

  tips6="tip-7: Maintain the effective correct details on your credit profile."

  tips3="tip-4:Checking Your Cibil Score Does not Affect your CIBIL SCORE"

  // Display the tips
  document.getElementById("tips").textContent = tips;
  document.getElementById("tips1").textContent = tips1;
  document.getElementById("tips2").textContent = tips2;
  document.getElementById("tips3").textContent = tips3;
  document.getElementById("tips4").textContent = tips4;
  document.getElementById("tips5").textContent = tips5;
  document.getElementById("tips6").textContent = tips6;
});