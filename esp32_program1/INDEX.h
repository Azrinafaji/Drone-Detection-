const char MAIN_page[] PROGMEM = R"=====(
<!DOCTYPE html>
<html>
<style>
.card {
  max-width: 400px;
  min-height: 250px;
  background-color: #00c292; /* Softer green */
  padding: 20px;
  color: #fff;
  margin: 20px auto;
  border-radius: 12px;
  box-shadow: 0 8px 16px rgba(0, 0, 0, 0.15);
  box-sizing: border-box;
  transition: transform 0.2s ease, box-shadow 0.2s ease;
}

.card:hover {
  transform: translateY(-5px);
  box-shadow: 0 12px 24px rgba(0, 0, 0, 0.2);
}
}
</style>
<body>

<div class="card">
  <h2>Ball Detection</h2><br>
  <h1>Infomation:<span id="ADCValue1">0</span></h1><br>
</div>
<script>

setInterval(function() {
  // Call a function repetatively with 2 Second interval
  getData1();


}, 2000); //2000mSeconds update rate

function getData1() {
  var xhttp = new XMLHttpRequest();
  xhttp.onreadystatechange = function() {
    if (this.readyState == 4 && this.status == 200) {
      document.getElementById("ADCValue1").innerHTML =
      this.responseText;
    }
  };
  xhttp.open("GET", "Person1ADC", true);
  xhttp.send();
}
</script>
</body>
</html>
)=====";
