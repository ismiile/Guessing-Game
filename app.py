import { useState, useEffect } from 'react';

export default function GuessingGame() {
  const [targetNumber, setTargetNumber] = useState(0);
  const [guess, setGuess] = useState('');
  const [attempts, setAttempts] = useState(0);
  const [message, setMessage] = useState('');
  const [gameWon, setGameWon] = useState(false);
  const [history, setHistory] = useState([]);

  useEffect(() => {
    startNewGame();
  }, []);

  const startNewGame = () => {
    const newNumber = Math.floor(Math.random() * 100) + 1;
    setTargetNumber(newNumber);
    setGuess('');
    setAttempts(0);
    setMessage('I\'m thinking of a number between 1 and 100. Can you guess it?');
    setGameWon(false);
    setHistory([]);
  };

  const handleGuess = () => {
    const numGuess = parseInt(guess);
    
    if (isNaN(numGuess) || numGuess < 1 || numGuess > 100) {
      setMessage('Please enter a valid number between 1 and 100!');
      return;
    }

    const newAttempts = attempts + 1;
    setAttempts(newAttempts);
    setHistory([...history, numGuess]);

    if (numGuess === targetNumber) {
      setMessage(`🎉 Congratulations! You guessed it in ${newAttempts} ${newAttempts === 1 ? 'attempt' : 'attempts'}!`);
      setGameWon(true);
    } else if (numGuess < targetNumber) {
      setMessage('📈 Too low! Try a higher number.');
    } else {
      setMessage('📉 Too high! Try a lower number.');
    }

    setGuess('');
  };

  const handleKeyPress = (e) => {
    if (e.key === 'Enter' && !gameWon) {
      handleGuess();
    }
  };

  return (
    <div className="min-h-screen bg-gradient-to-br from-purple-500 via-pink-500 to-red-500 flex items-center justify-center p-4">
      <div className="bg-white rounded-2xl shadow-2xl p-8 max-w-md w-full">
        <h1 className="text-4xl font-bold text-center mb-2 text-gray-800">
          🎲 Guessing Game
        </h1>
        <p className="text-center text-gray-600 mb-6">Guess the number between 1-100</p>

        <div className="bg-gradient-to-r from-purple-100 to-pink-100 rounded-lg p-4 mb-6">
          <p className="text-center text-lg font-medium text-gray-700">{message}</p>
        </div>

        <div className="mb-6">
          <p className="text-center text-2xl font-bold text-purple-600 mb-2">
            Attempts: {attempts}
          </p>
        </div>

        {!gameWon ? (
          <div className="space-y-4">
            <input
              type="number"
              value={guess}
              onChange={(e) => setGuess(e.target.value)}
              onKeyPress={handleKeyPress}
              placeholder="Enter your guess"
              min="1"
              max="100"
              className="w-full px-4 py-3 text-lg border-2 border-purple-300 rounded-lg focus:outline-none focus:border-purple-500 transition"
            />
            <button
              onClick={handleGuess}
              className="w-full bg-gradient-to-r from-purple-600 to-pink-600 text-white font-bold py-3 px-6 rounded-lg hover:from-purple-700 hover:to-pink-700 transition transform hover:scale-105"
            >
              Submit Guess
            </button>
          </div>
        ) : (
          <button
            onClick={startNewGame}
            className="w-full bg-gradient-to-r from-green-500 to-blue-500 text-white font-bold py-3 px-6 rounded-lg hover:from-green-600 hover:to-blue-600 transition transform hover:scale-105"
          >
            🔄 Play Again
          </button>
        )}

        {history.length > 0 && (
          <div className="mt-6">
            <h3 className="text-sm font-semibold text-gray-600 mb-2">Your Guesses:</h3>
            <div className="flex flex-wrap gap-2">
              {history.map((h, i) => (
                <span
                  key={i}
                  className="bg-gray-200 text-gray-700 px-3 py-1 rounded-full text-sm"
                >
                  {h}
                </span>
              ))}
            </div>
          </div>
        )}
      </div>
    </div>
  );
}
