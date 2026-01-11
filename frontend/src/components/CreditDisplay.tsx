/**
 * Composant pour afficher le solde de crédits de l'utilisateur.
 * Affiche également le statut de la période d'essai.
 */

import React, { useEffect, useState } from 'react';
import { getCreditBalance, CreditBalance } from '../services/api';
import '../styles/CreditDisplay.css';

const CreditDisplay: React.FC = () => {
  const [credits, setCredits] = useState<CreditBalance | null>(null);
  const [isLoading, setIsLoading] = useState(true);

  useEffect(() => {
    loadCredits();
  }, []);

  const loadCredits = async () => {
    try {
      const data = await getCreditBalance();
      setCredits(data);
    } catch (error) {
      console.error('Erreur lors du chargement des crédits', error);
    } finally {
      setIsLoading(false);
    }
  };

  if (isLoading) {
    return <div className="credit-display loading">Chargement...</div>;
  }

  if (!credits) {
    return null;
  }

  return (
    <div className="credit-display">
      <div className="credit-balance">
        <span className="credit-icon">✨</span>
        <span className="credit-amount">{credits.remaining_credits}</span>
        <span className="credit-label">crédits</span>
      </div>
      
      {credits.is_trial_active && credits.days_remaining_in_trial !== null && (
        <div className="trial-badge">
          <span className="trial-icon">🎁</span>
          <span className="trial-text">
            Essai gratuit : {credits.days_remaining_in_trial} jour{credits.days_remaining_in_trial > 1 ? 's' : ''} restant{credits.days_remaining_in_trial > 1 ? 's' : ''}
          </span>
        </div>
      )}
      
      {credits.remaining_credits < 10 && (
        <div className="credit-warning">
          ⚠️ Crédits faibles. <a href="/pricing">Recharger</a>
        </div>
      )}
    </div>
  );
};

export default CreditDisplay;
