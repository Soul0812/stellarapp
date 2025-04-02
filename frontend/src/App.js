import React, { useState } from 'react';
import axios from 'axios';
import QRCode from 'qrcode.react';

function App() {
  const [account, setAccount] = useState({});
  const [balance, setBalance] = useState([]);
  const [publicKey, setPublicKey] = useState("");

  const createAccount = async () => {
    const res = await axios.get("/create_account");
    setAccount(res.data);
  };

  const fetchBalance = async () => {
    const res = await axios.get(`/balance/${publicKey}`);
    setBalance(res.data);
  };

  return (
    <div style={{ padding: 20 }}>
      <h1>Stellar Wallet</h1>
      <button onClick={createAccount}>Create Account</button>
      {account.public && (
        <div>
          <p>Public: {account.public}</p>
          <p>Secret: {account.secret}</p>
          <QRCode value={account.public} />
        </div>
      )}

      <hr />

      <input
        placeholder="Enter public key"
        value={publicKey}
        onChange={(e) => setPublicKey(e.target.value)}
        style={{ width: "100%" }}
      />
      <button onClick={fetchBalance}>Get Balance</button>
      <pre>{JSON.stringify(balance, null, 2)}</pre>
    </div>
  );
}

export default App;
