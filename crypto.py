#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
Enhanced Mobile Crypto Trading Bot - Optimized for Termux & PC
Created by: Evan Atharasya
Optimized for: Mobile (Termux) and Desktop compatibility
Version: 2.0 Mobile Enhanced
"""

import requests
import time
import json
import hashlib
import hmac
import math
import signal
import sys
import os
from datetime import datetime, timezone
from typing import Dict, List, Optional, Tuple
import logging
from collections import deque
import threading
from dataclasses import dataclass, asdict

# Mobile-optimized logging setup
def setup_mobile_logging():
    """Setup logging yang optimized untuk mobile"""
    log_format = '%(asctime)s - %(levelname)s - %(message)s'
    
    # Reduced file size for mobile storage
    handlers = [
        logging.handlers.RotatingFileHandler(
            'crypto_mobile.log', 
            maxBytes=1024*1024,  # 1MB max
            backupCount=2
        ),
        logging.StreamHandler()
    ]
    
    logging.basicConfig(
        level=logging.INFO,
        format=log_format,
        handlers=handlers
    )

# Import with fallback for mobile compatibility
try:
    import logging.handlers
    setup_mobile_logging()
except ImportError:
    logging.basicConfig(level=logging.INFO)

@dataclass
class MobileTechnicalIndicators:
    """Mobile-optimized technical indicators"""
    rsi: float = 50.0
    macd_line: float = 0.0
    signal_line: float = 0.0
    histogram: float = 0.0
    bb_upper: float = 0.0
    bb_middle: float = 0.0
    bb_lower: float = 0.0
    ema_9: float = 0.0
    ema_21: float = 0.0
    ema_50: float = 0.0
    volume_ratio: float = 1.0
    atr: float = 0.0
    trend_strength: float = 0.0
    volatility_score: float = 0.0
    
    def to_dict(self):
        return asdict(self)

class MobileEnhancedConfig:
    """Mobile-optimized configuration with better risk management"""
    
    def __init__(self, config_file='config.json'):
        self.load_config(config_file)
        self._setup_mobile_optimizations()
        
    def _setup_mobile_optimizations(self):
        """Setup optimizations specific for mobile"""
        # Detect if running on mobile (Termux)
        self.is_mobile = self._detect_mobile_environment()
        
        if self.is_mobile:
            # Mobile-specific adjustments
            self.loop_delay = max(15, self.loop_delay)  # Slower for battery
            self.max_concurrent_trades = min(2, self.max_concurrent_trades)  # Less memory
            self.volume_history_length = min(20, self.volume_history_length)
            self.print_notification("📱 Mobile environment detected - optimizations applied", "INFO")
        
    def _detect_mobile_environment(self) -> bool:
        """Detect if running on mobile (Termux)"""
        termux_indicators = [
            os.environ.get('PREFIX', '').startswith('/data/data/com.termux'),
            os.path.exists('/data/data/com.termux'),
            'termux' in os.environ.get('PATH', '').lower(),
            os.environ.get('ANDROID_DATA') is not None
        ]
        return any(termux_indicators)
        
    def load_config(self, config_file: str):
        try:
            with open(config_file, 'r') as f:
                config = json.load(f)
        except (FileNotFoundError, json.JSONDecodeError):
            config = {}
            self.print_notification("⚠️ Config file tidak ditemukan, menggunakan mobile-optimized defaults", "WARNING")
        
        # Enhanced Trading Configuration (More Conservative)
        self.trade_amount = config.get('trade_amount', 15000)  # Smaller for mobile
        self.max_trade_amount = config.get('max_trade_amount', 30000)
        self.min_trade_amount = config.get('min_trade_amount', 8000)
        
        # Improved Risk Management (More Conservative)
        self.take_profit = config.get('take_profit', 0.025)  # 2.5% (increased)
        self.stop_loss = config.get('stop_loss', 0.008)     # 0.8% (tighter)
        self.trailing_stop = config.get('trailing_stop', 0.012)  # 1.2% trailing
        self.max_daily_loss = config.get('max_daily_loss', 0.02)  # 2% (more conservative)
        self.max_portfolio_heat = config.get('max_portfolio_heat', 0.10)  # 10%
        self.consecutive_loss_limit = config.get('consecutive_loss_limit', 2)
        
        # Enhanced Position Sizing
        self.base_risk_pct = config.get('base_risk_pct', 0.005)  # 0.5% (reduced)
        self.volatility_adjustment = config.get('volatility_adjustment', True)
        self.atr_multiplier = config.get('atr_multiplier', 2.0)
        self.position_sizing_method = config.get('position_sizing_method', 'volatility_adjusted')
        
        # Smart Technical Analysis
        self.rsi_period = config.get('rsi_period', 14)  # Standard RSI
        self.rsi_oversold = config.get('rsi_oversold', 35)  # More conservative
        self.rsi_overbought = config.get('rsi_overbought', 65)  # More conservative
        self.rsi_extreme_oversold = config.get('rsi_extreme_oversold', 25)
        self.rsi_extreme_overbought = config.get('rsi_extreme_overbought', 75)
        
        # MACD Settings (More responsive)
        self.macd_fast = config.get('macd_fast', 5)
        self.macd_slow = config.get('macd_slow', 13)
        self.macd_signal = config.get('macd_signal', 8)
        
        # Bollinger Bands (Crypto optimized)
        self.bb_period = config.get('bb_period', 20)
        self.bb_std = config.get('bb_std', 2.2)
        
        # EMA periods
        self.ema_fast = config.get('ema_fast', 8)
        self.ema_medium = config.get('ema_medium', 21)
        self.ema_slow = config.get('ema_slow', 50)
        
        # Enhanced Volume Analysis
        self.volume_spike_multiplier = config.get('volume_spike_multiplier', 1.8)  # More sensitive
        self.volume_history_length = config.get('volume_history_length', 25)
        self.min_volume_idr = config.get('min_volume_idr', 150000000)  # 150M IDR
        self.volume_confirmation = config.get('volume_confirmation', True)
        
        # Smart Market Structure
        self.max_concurrent_trades = config.get('max_concurrent_trades', 2)  # Reduced for mobile
        self.top_coins_count = config.get('top_coins_count', 6)
        self.cooldown_period = config.get('cooldown_period', 900)  # 15 minutes
        self.pair_cooldown = config.get('pair_cooldown', {})
        
        # Enhanced Safety Filters
        self.avoid_peak_threshold = config.get('avoid_peak_threshold', 0.80)  # More conservative
        self.min_price_increase = config.get('min_price_increase', 0.015)  # 1.5%
        self.max_price_increase = config.get('max_price_increase', 0.06)   # 6%
        self.max_price_position = config.get('max_price_position', 0.50)   # 50%
        self.market_fear_threshold = config.get('market_fear_threshold', 0.15)  # Stop trading in high fear
        
        # Mobile-Optimized Timing
        self.loop_delay = config.get('loop_delay', 18)  # Slower for battery
        self.error_delay = config.get('error_delay', 45)
        self.connection_timeout = config.get('connection_timeout', 25)  # Longer for mobile
        
        # Enhanced Trend Following
        self.trend_confirmation_periods = config.get('trend_confirmation_periods', 3)
        self.trend_strength_threshold = config.get('trend_strength_threshold', 0.6)
        self.use_trend_following = config.get('use_trend_following', True)
        
        # Smart Exit Strategies
        self.use_trailing_stop = config.get('use_trailing_stop', True)
        self.profit_scaling = config.get('profit_scaling', True)
        self.time_based_exit = config.get('time_based_exit', True)
        self.max_holding_time = config.get('max_holding_time', 14400)  # 4 hours
        
        # State tracking
        self.coin_last_bought = {}
        self.daily_pnl = 0.0
        self.consecutive_losses = 0
        self.last_reset_day = datetime.now().day
        self.total_trades = 0
        self.winning_trades = 0
        
    def save_config(self, config_file='config.json'):
        """Save current configuration"""
        config_data = {
            'trade_amount': self.trade_amount,
            'max_trade_amount': self.max_trade_amount,
            'min_trade_amount': self.min_trade_amount,
            'take_profit': self.take_profit,
            'stop_loss': self.stop_loss,
            'trailing_stop': self.trailing_stop,
            'max_daily_loss': self.max_daily_loss,
            'max_portfolio_heat': self.max_portfolio_heat,
            'consecutive_loss_limit': self.consecutive_loss_limit,
            'base_risk_pct': self.base_risk_pct,
            'volatility_adjustment': self.volatility_adjustment,
            'atr_multiplier': self.atr_multiplier,
            'position_sizing_method': self.position_sizing_method,
            'rsi_period': self.rsi_period,
            'rsi_oversold': self.rsi_oversold,
            'rsi_overbought': self.rsi_overbought,
            'rsi_extreme_oversold': self.rsi_extreme_oversold,
            'rsi_extreme_overbought': self.rsi_extreme_overbought,
            'macd_fast': self.macd_fast,
            'macd_slow': self.macd_slow,
            'macd_signal': self.macd_signal,
            'bb_period': self.bb_period,
            'bb_std': self.bb_std,
            'ema_fast': self.ema_fast,
            'ema_medium': self.ema_medium,
            'ema_slow': self.ema_slow,
            'volume_spike_multiplier': self.volume_spike_multiplier,
            'volume_history_length': self.volume_history_length,
            'min_volume_idr': self.min_volume_idr,
            'volume_confirmation': self.volume_confirmation,
            'max_concurrent_trades': self.max_concurrent_trades,
            'top_coins_count': self.top_coins_count,
            'cooldown_period': self.cooldown_period,
            'avoid_peak_threshold': self.avoid_peak_threshold,
            'min_price_increase': self.min_price_increase,
            'max_price_increase': self.max_price_increase,
            'max_price_position': self.max_price_position,
            'market_fear_threshold': self.market_fear_threshold,
            'loop_delay': self.loop_delay,
            'error_delay': self.error_delay,
            'connection_timeout': self.connection_timeout,
            'trend_confirmation_periods': self.trend_confirmation_periods,
            'trend_strength_threshold': self.trend_strength_threshold,
            'use_trend_following': self.use_trend_following,
            'use_trailing_stop': self.use_trailing_stop,
            'profit_scaling': self.profit_scaling,
            'time_based_exit': self.time_based_exit,
            'max_holding_time': self.max_holding_time
        }
        
        with open(config_file, 'w') as f:
            json.dump(config_data, f, indent=2)
        
    def print_notification(self, message: str, notification_type: str = "INFO"):
        """Mobile-optimized notification system"""
        timestamp = datetime.now(timezone.utc).strftime("%H:%M:%S")
        
        # Mobile-friendly colors (visible in Termux)
        colors = {
            "INFO": "\033[36m",      # Cyan
            "SUCCESS": "\033[32m",   # Green  
            "WARNING": "\033[33m",   # Yellow
            "ERROR": "\033[31m",     # Red
            "BUY": "\033[92m",       # Bright Green
            "SELL": "\033[91m",      # Bright Red
            "ANALYSIS": "\033[35m",  # Magenta
            "TECHNICAL": "\033[94m", # Blue
            "RISK": "\033[31m",      # Red
            "PROFIT": "\033[92m",    # Bright Green
            "LOSS": "\033[91m",      # Bright Red
            "MOBILE": "\033[96m"     # Bright Cyan
        }
        
        reset_color = "\033[0m"
        color = colors.get(notification_type, colors["INFO"])
        
        # Mobile-optimized format (shorter lines)
        mobile_prefix = "📱" if self.is_mobile else "💻"
        print(f"{color}[{timestamp}] {mobile_prefix} {notification_type}: {message}{reset_color}")
    
    def display_mobile_config(self):
        """Mobile-optimized configuration display"""
        device_type = "MOBILE (Termux)" if self.is_mobile else "DESKTOP"
        print("\n" + "="*50)
        print(f"🚀 MOBILE CRYPTO BOT - {device_type}")
        print("="*50)
        print(f"💰 Trade: Rp{self.trade_amount:,}")
        print(f"📈 TP: {self.take_profit*100:.1f}% | SL: {self.stop_loss*100:.1f}%")
        print(f"🛡️ Trail: {self.trailing_stop*100:.1f}% | Risk: {self.base_risk_pct*100:.1f}%")
        print(f"🔄 Max Concurrent: {self.max_concurrent_trades}")
        print(f"📊 RSI: {self.rsi_period}({self.rsi_oversold}-{self.rsi_overbought})")
        print(f"📊 MACD: {self.macd_fast}-{self.macd_slow}-{self.macd_signal}")
        print(f"📈 Volume: {self.volume_spike_multiplier}x")
        print(f"⏱️ Loop: {self.loop_delay}s | Cooldown: {self.cooldown_period}s")
        if self.is_mobile:
            print("📱 Mobile optimizations: ON")
        print("="*50)

class MobileSignalHandler:
    """Mobile-friendly signal handler for graceful shutdown"""
    
    def __init__(self):
        self.shutdown_requested = False
        self.setup_handlers()
    
    def setup_handlers(self):
        """Setup signal handlers for mobile compatibility"""
        try:
            signal.signal(signal.SIGINT, self.signal_handler)
            signal.signal(signal.SIGTERM, self.signal_handler)
        except (AttributeError, OSError):
            # Some signals might not be available on mobile
            pass
    
    def signal_handler(self, signum, frame):
        """Handle shutdown signals gracefully"""
        print(f"\n📱 Received shutdown signal ({signum})")
        self.shutdown_requested = True

class MobileEnhancedCryptoBot:
    """Mobile-Enhanced Crypto Bot with improved risk management"""
    
    def __init__(self, api_key: str, secret_key: str, config: MobileEnhancedConfig = None):
        """Initialize mobile-enhanced bot"""
        if not self.validate_credentials(api_key, secret_key):
            raise ValueError("❌ Invalid API credentials")
        
        self.api_key = api_key
        self.secret_key = secret_key
        self.base_url = "https://indodax.com"
        self.config = config if config else MobileEnhancedConfig()
        
        # Core state
        self.active_trades = {}
        self.trade_history = []
        self.current_balance = {'idr': 0}
        self.last_nonce = 0
        self.last_loop_time = time.time()
        
        # Enhanced tracking for mobile
        self.price_history = {}
        self.volume_history = {}
        self.technical_cache = {}
        self.performance_metrics = {}
        
        # Mobile optimizations
        self.signal_handler = MobileSignalHandler()
        self.last_save_time = time.time()
        self.connection_retry_count = 0
        
        # Performance tracking
        self.daily_stats = {
            'trades_today': 0,
            'profit_today': 0.0,
            'loss_today': 0.0,
            'win_rate': 0.0,
            'max_drawdown': 0.0,
            'last_reset': datetime.now().date()
        }
        
        self.load_mobile_state()
        self.config.print_notification("🤖 Mobile Enhanced Bot initialized", "SUCCESS")
    
    def validate_credentials(self, api_key: str, secret_key: str) -> bool:
        """Validate API credentials"""
        return bool(api_key and secret_key and len(api_key) >= 8 and len(secret_key) >= 16)
    
    def test_mobile_connection(self) -> bool:
        """Test API connection with mobile optimizations"""
        try:
            self.config.print_notification("🔌 Testing mobile connection...", "MOBILE")
            
            # Use shorter timeout for mobile
            response = requests.get(
                f"{self.base_url}/api/ticker/btc_idr", 
                timeout=self.config.connection_timeout
            )
            
            if response.status_code == 200:
                balance = self.get_account_balance()
                if balance:
                    idr_balance = float(balance.get('balance', {}).get('idr', 0))
                    self.config.print_notification(
                        f"✅ Mobile connection OK | Rp{idr_balance:,.0f}", 
                        "SUCCESS"
                    )
                    return True
            
            self.config.print_notification("❌ Mobile connection failed", "ERROR")
            return False
            
        except Exception as e:
            self.config.print_notification(f"❌ Mobile connection error: {str(e)}", "ERROR")
            return False
    
    # Enhanced Mathematical Functions
    def calculate_enhanced_rsi(self, prices: List[float], period: int = 14) -> float:
        """Enhanced RSI with smoothing for better signals"""
        if len(prices) < period + 1:
            return 50.0
        
        gains = []
        losses = []
        
        for i in range(1, len(prices)):
            change = prices[i] - prices[i-1]
            gains.append(max(change, 0))
            losses.append(max(-change, 0))
        
        if len(gains) < period:
            return 50.0
        
        # Use Wilder's smoothing method
        avg_gain = sum(gains[:period]) / period
        avg_loss = sum(losses[:period]) / period
        
        for i in range(period, len(gains)):
            avg_gain = (avg_gain * (period - 1) + gains[i]) / period
            avg_loss = (avg_loss * (period - 1) + losses[i]) / period
        
        if avg_loss == 0:
            return 100.0
        
        rs = avg_gain / avg_loss
        rsi = 100 - (100 / (1 + rs))
        return max(0, min(100, rsi))
    
    def calculate_adaptive_macd(self, prices: List[float]) -> Tuple[float, float, float]:
        """Adaptive MACD for crypto volatility"""
        if len(prices) < max(self.config.macd_slow, self.config.macd_signal):
            return 0.0, 0.0, 0.0
        
        # Calculate EMAs
        def ema(data, period):
            if len(data) < period:
                return data[-1] if data else 0
            multiplier = 2 / (period + 1)
            ema_val = data[0]
            for price in data[1:]:
                ema_val = (price * multiplier) + (ema_val * (1 - multiplier))
            return ema_val
        
        ema_fast = ema(prices, self.config.macd_fast)
        ema_slow = ema(prices, self.config.macd_slow)
        macd_line = ema_fast - ema_slow
        
        # Signal line calculation
        macd_history = [macd_line] * min(len(prices), self.config.macd_signal)
        signal_line = ema(macd_history, self.config.macd_signal)
        histogram = macd_line - signal_line
        
        return macd_line, signal_line, histogram
    
    def calculate_dynamic_bollinger(self, prices: List[float]) -> Tuple[float, float, float]:
        """Dynamic Bollinger Bands with volatility adjustment"""
        if len(prices) < self.config.bb_period:
            return 0.0, 0.0, 0.0
        
        recent_prices = prices[-self.config.bb_period:]
        sma = sum(recent_prices) / len(recent_prices)
        
        # Calculate standard deviation
        variance = sum((price - sma) ** 2 for price in recent_prices) / len(recent_prices)
        std_dev = math.sqrt(variance)
        
        # Dynamic standard deviation multiplier based on volatility
        volatility = std_dev / sma if sma > 0 else 0
        dynamic_std = self.config.bb_std
        
        if volatility > 0.05:  # High volatility
            dynamic_std *= 1.2
        elif volatility < 0.02:  # Low volatility
            dynamic_std *= 0.8
        
        upper = sma + (std_dev * dynamic_std)
        lower = sma - (std_dev * dynamic_std)
        
        return upper, sma, lower
    
    def calculate_trend_strength(self, prices: List[float]) -> float:
        """Calculate trend strength for better entry timing"""
        if len(prices) < 20:
            return 0.0
        
        # Calculate multiple EMAs
        ema_short = self.calculate_ema(prices, 8)
        ema_medium = self.calculate_ema(prices, 21)
        ema_long = self.calculate_ema(prices, 50)
        
        current_price = prices[-1]
        
        # Trend alignment score
        trend_score = 0.0
        
        # Price above EMAs
        if current_price > ema_short:
            trend_score += 0.3
        if current_price > ema_medium:
            trend_score += 0.3
        if current_price > ema_long:
            trend_score += 0.2
        
        # EMA ordering
        if ema_short > ema_medium:
            trend_score += 0.1
        if ema_medium > ema_long:
            trend_score += 0.1
        
        return min(1.0, trend_score)
    
    def calculate_volatility_score(self, prices: List[float]) -> float:
        """Calculate volatility score for position sizing"""
        if len(prices) < 14:
            return 0.5
        
        returns = []
        for i in range(1, len(prices)):
            ret = (prices[i] - prices[i-1]) / prices[i-1]
            returns.append(ret)
        
        # Calculate volatility (standard deviation of returns)
        if len(returns) < 2:
            return 0.5
        
        mean_return = sum(returns) / len(returns)
        variance = sum((r - mean_return) ** 2 for r in returns) / len(returns)
        volatility = math.sqrt(variance)
        
        # Normalize to 0-1 scale
        normalized_volatility = min(1.0, volatility / 0.1)  # 10% vol = max score
        
        return normalized_volatility
    
    def calculate_ema(self, values: List[float], period: int) -> float:
        """Enhanced EMA calculation"""
        if len(values) < period:
            return values[-1] if values else 0.0
        
        multiplier = 2 / (period + 1)
        ema = values[0]
        
        for value in values[1:]:
            ema = (value * multiplier) + (ema * (1 - multiplier))
        
        return ema
    
    def calculate_atr(self, highs: List[float], lows: List[float], closes: List[float], period: int = 14) -> float:
        """Enhanced ATR calculation"""
        if len(closes) < period + 1:
            return 0.0
        
        true_ranges = []
        for i in range(1, min(len(closes), period + 1)):
            high_low = highs[i] - lows[i]
            high_close = abs(highs[i] - closes[i-1])
            low_close = abs(lows[i] - closes[i-1])
            true_range = max(high_low, high_close, low_close)
            true_ranges.append(true_range)
        
        return sum(true_ranges) / len(true_ranges) if true_ranges else 0.0
    
    def update_mobile_price_history(self, ticker_data: Dict):
        """Mobile-optimized price history update"""
        for pair, data in ticker_data.items():
            try:
                # Skip USDT pairs (no vol_idr)
                if pair.endswith('_usdt'):
                    continue
                    
                current_price = float(data['last'])
                high_24h = float(data['high'])
                low_24h = float(data['low'])
                volume_idr = float(data.get('vol_idr', 0))
                
                if volume_idr == 0:
                    continue
                
                # Initialize with smaller history for mobile
                if pair not in self.price_history:
                    self.price_history[pair] = {
                        'prices': deque(maxlen=50),  # Reduced for mobile
                        'highs': deque(maxlen=25),
                        'lows': deque(maxlen=25),
                        'volumes': deque(maxlen=25)
                    }
                
                # Update data
                history = self.price_history[pair]
                history['prices'].append(current_price)
                history['highs'].append(high_24h)
                history['lows'].append(low_24h)
                history['volumes'].append(volume_idr)
                
                # Volume history for spike detection
                if pair not in self.volume_history:
                    self.volume_history[pair] = deque(maxlen=self.config.volume_history_length)
                self.volume_history[pair].append(volume_idr)
                
            except (ValueError, KeyError):
                continue
    
    def calculate_mobile_indicators(self, pair: str) -> MobileTechnicalIndicators:
        """Calculate technical indicators optimized for mobile"""
        indicators = MobileTechnicalIndicators()
        
        if pair not in self.price_history:
            return indicators
        
        price_data = self.price_history[pair]
        prices = list(price_data['prices'])
        highs = list(price_data['highs'])
        lows = list(price_data['lows'])
        volumes = list(price_data['volumes'])
        
        if len(prices) < 10:
            return indicators
        
        try:
            # Enhanced technical calculations
            indicators.rsi = self.calculate_enhanced_rsi(prices, self.config.rsi_period)
            indicators.macd_line, indicators.signal_line, indicators.histogram = self.calculate_adaptive_macd(prices)
            indicators.bb_upper, indicators.bb_middle, indicators.bb_lower = self.calculate_dynamic_bollinger(prices)
            
            # EMAs
            if len(prices) >= self.config.ema_fast:
                indicators.ema_9 = self.calculate_ema(prices, self.config.ema_fast)
            if len(prices) >= self.config.ema_medium:
                indicators.ema_21 = self.calculate_ema(prices, self.config.ema_medium)
            if len(prices) >= self.config.ema_slow:
                indicators.ema_50 = self.calculate_ema(prices, self.config.ema_slow)
            
            # Enhanced metrics
            indicators.trend_strength = self.calculate_trend_strength(prices)
            indicators.volatility_score = self.calculate_volatility_score(prices)
            
            # Volume analysis
            if len(volumes) > 1:
                avg_volume = sum(volumes[:-1]) / len(volumes[:-1])
                indicators.volume_ratio = volumes[-1] / avg_volume if avg_volume > 0 else 1.0
            
            # ATR
            if len(highs) >= 14 and len(lows) >= 14:
                indicators.atr = self.calculate_atr(highs, lows, prices)
            
        except Exception as e:
            self.config.print_notification(f"❌ Indicator calculation error for {pair}: {e}", "ERROR")
        
        return indicators
    
    def smart_position_sizing(self, pair: str, current_price: float, indicators: MobileTechnicalIndicators) -> float:
        """Smart position sizing based on multiple factors"""
        base_amount = self.config.trade_amount
        
        if not self.config.volatility_adjustment:
            return base_amount
        
        # Volatility adjustment
        volatility_factor = 1.0
        if indicators.volatility_score > 0:
            if indicators.volatility_score > 0.7:  # Very high volatility
                volatility_factor = 0.6
            elif indicators.volatility_score > 0.5:  # High volatility
                volatility_factor = 0.75
            elif indicators.volatility_score > 0.3:  # Medium volatility
                volatility_factor = 0.9
            elif indicators.volatility_score < 0.15:  # Low volatility
                volatility_factor = 1.25
        
        # Trend strength adjustment
        trend_factor = 0.8 + (indicators.trend_strength * 0.4)  # 0.8 to 1.2
        
        # RSI adjustment
        rsi_factor = 1.0
        if indicators.rsi < self.config.rsi_extreme_oversold:
            rsi_factor = 1.3  # Increase size on extreme oversold
        elif indicators.rsi > self.config.rsi_extreme_overbought:
            rsi_factor = 0.5  # Reduce size on extreme overbought
        
        # Portfolio heat adjustment
        active_trades_factor = 1.0 - (len(self.active_trades) * 0.1)
        active_trades_factor = max(0.5, active_trades_factor)
        
        # Calculate final amount
        adjusted_amount = base_amount * volatility_factor * trend_factor * rsi_factor * active_trades_factor
        adjusted_amount = max(self.config.min_trade_amount, 
                            min(self.config.max_trade_amount, adjusted_amount))
        
        self.config.print_notification(
            f"📏 {pair} Smart sizing: Vol={volatility_factor:.2f}, "
            f"Trend={trend_factor:.2f}, RSI={rsi_factor:.2f}, "
            f"Final=Rp{adjusted_amount:,.0f}", 
            "TECHNICAL"
        )
        
        return adjusted_amount
    
    def advanced_market_analysis(self, pair: str, data: Dict, indicators: MobileTechnicalIndicators) -> Tuple[bool, str, float]:
        """Advanced market analysis with mobile optimization"""
        try:
            current_price = float(data['last'])
            high_24h = float(data['high'])
            low_24h = float(data['low'])
            volume_idr = float(data.get('vol_idr', 0))
            
            confidence_score = 0.0
            signals = []
            
            # Volume analysis (Essential for mobile)
            if volume_idr < self.config.min_volume_idr:
                return False, f"Volume too low: Rp{volume_idr:,.0f}", 0.0
            
            # Volume spike confirmation
            if self.config.volume_confirmation and indicators.volume_ratio > 0:
                if indicators.volume_ratio < self.config.volume_spike_multiplier:
                    return False, f"Volume spike insufficient: {indicators.volume_ratio:.2f}x", 0.0
                
                # Enhanced volume scoring
                volume_score = min(0.35, indicators.volume_ratio / 8)
                confidence_score += volume_score
                signals.append(f"Vol:{indicators.volume_ratio:.1f}x")
            
            # Enhanced RSI analysis
            if indicators.rsi > 0:
                if indicators.rsi < self.config.rsi_extreme_oversold:
                    confidence_score += 0.35  # Strong buy signal
                    signals.append(f"RSI:ExtremeOS({indicators.rsi:.0f})")
                elif self.config.rsi_oversold <= indicators.rsi <= self.config.rsi_overbought:
                    if 40 <= indicators.rsi <= 60:  # Sweet spot
                        confidence_score += 0.25
                        signals.append(f"RSI:Good({indicators.rsi:.0f})")
                    else:
                        confidence_score += 0.15
                        signals.append(f"RSI:OK({indicators.rsi:.0f})")
                elif indicators.rsi > self.config.rsi_extreme_overbought:
                    return False, f"RSI extremely overbought: {indicators.rsi:.1f}", confidence_score
                else:
                    confidence_score -= 0.1
                    signals.append(f"RSI:High({indicators.rsi:.0f})")
            
            # Enhanced MACD analysis
            if indicators.macd_line != 0 and indicators.signal_line != 0:
                if indicators.macd_line > indicators.signal_line:
                    if indicators.histogram > 0:
                        confidence_score += 0.25  # Strong bullish
                        signals.append("MACD:Bull++")
                    else:
                        confidence_score += 0.15  # Bullish divergence
                        signals.append("MACD:Bull+")
                else:
                    if indicators.histogram < -0.001:  # Strong bearish
                        return False, "MACD strongly bearish", confidence_score
                    confidence_score -= 0.05
                    signals.append("MACD:Bear")
            
            # Trend strength analysis
            if indicators.trend_strength > self.config.trend_strength_threshold:
                trend_bonus = indicators.trend_strength * 0.3
                confidence_score += trend_bonus
                signals.append(f"Trend:{indicators.trend_strength:.2f}")
            elif indicators.trend_strength < 0.3:
                return False, f"Weak trend: {indicators.trend_strength:.2f}", confidence_score
            
            # EMA trend confirmation
            current_price = float(data['last'])
            ema_score = 0
            
            if indicators.ema_9 > 0 and indicators.ema_21 > 0:
                if current_price > indicators.ema_9 > indicators.ema_21:
                    if indicators.ema_50 > 0 and indicators.ema_21 > indicators.ema_50:
                        ema_score = 0.3  # Perfect alignment
                        signals.append("EMA:Perfect")
                    else:
                        ema_score = 0.2
                        signals.append("EMA:Good")
                elif current_price > indicators.ema_21:
                    ema_score = 0.1
                    signals.append("EMA:OK")
                else:
                    ema_score = -0.1
                    signals.append("EMA:Weak")
            
            confidence_score += ema_score
            
            # Bollinger Bands analysis
            if indicators.bb_lower > 0 and indicators.bb_upper > 0:
                bb_position = (current_price - indicators.bb_lower) / (indicators.bb_upper - indicators.bb_lower)
                
                if bb_position < 0.2:  # Near lower band
                    confidence_score += 0.2
                    signals.append("BB:Low")
                elif bb_position > 0.8:  # Near upper band
                    return False, f"Near Bollinger upper band: {bb_position:.2f}", confidence_score
                elif 0.3 <= bb_position <= 0.7:  # Middle zone
                    confidence_score += 0.1
                    signals.append("BB:Mid")
            
            # Price position safety checks
            if high_24h > 0 and low_24h > 0:
                price_position = (current_price - low_24h) / (high_24h - low_24h)
                price_from_high = (high_24h - current_price) / high_24h
                price_increase = (current_price - low_24h) / low_24h
                
                # Enhanced safety filters
                if price_from_high < (1 - self.config.avoid_peak_threshold):
                    return False, f"Too near high: {(current_price/high_24h)*100:.1f}%", confidence_score
                
                if price_increase > self.config.max_price_increase:
                    return False, f"Already pumped: {price_increase*100:.1f}%", confidence_score
                
                if price_position > self.config.max_price_position:
                    return False, f"High price position: {price_position*100:.1f}%", confidence_score
                
                # Good position bonus
                if 0.1 <= price_position <= 0.5:
                    position_bonus = 0.15 * (0.5 - price_position) / 0.4
                    confidence_score += position_bonus
                    signals.append(f"Pos:{price_position:.2f}")
            
            # Volatility check
            if indicators.volatility_score > 0.8:
                return False, f"Volatility too high: {indicators.volatility_score:.2f}", confidence_score
            elif indicators.volatility_score < 0.05:
                return False, f"Volatility too low: {indicators.volatility_score:.2f}", confidence_score
            
            # Cooldown check
            current_time = time.time()
            if pair in self.config.coin_last_bought:
                time_diff = current_time - self.config.coin_last_bought[pair]
                if time_diff < self.config.cooldown_period:
                    remaining = self.config.cooldown_period - time_diff
                    return False, f"Cooldown: {remaining:.0f}s", confidence_score
            
            # Market timing bonus
            if self.is_optimal_mobile_time():
                confidence_score += 0.08
                signals.append("OptTime")
            
            # Final confidence evaluation
            min_confidence = 0.7 if self.config.is_mobile else 0.65
            
            if confidence_score >= min_confidence:
                signal_text = " | ".join(signals[:6])  # Limit for mobile display
                return True, f"STRONG - Score:{confidence_score:.2f} ({signal_text})", confidence_score
            else:
                return False, f"Low confidence: {confidence_score:.2f} < {min_confidence}", confidence_score
                
        except Exception as e:
            return False, f"Analysis error: {str(e)}", 0.0
    
    def is_optimal_mobile_time(self) -> bool:
        """Check optimal trading time for mobile (battery consideration)"""
        current_utc = datetime.now(timezone.utc)
        hour = current_utc.hour
        
        # Extended optimal hours for mobile: 13:00-17:00 UTC (peak activity)
        return 13 <= hour <= 17
    
    def enhanced_risk_management(self) -> Tuple[bool, str]:
        """Enhanced risk management for mobile trading"""
        current_date = datetime.now().date()
        
        # Reset daily stats
        if current_date != self.daily_stats['last_reset']:
            self.daily_stats = {
                'trades_today': 0,
                'profit_today': 0.0,
                'loss_today': 0.0,
                'win_rate': 0.0,
                'max_drawdown': 0.0,
                'last_reset': current_date
            }
            self.config.daily_pnl = 0.0
            self.config.consecutive_losses = 0
        
        # Daily loss limit
        if abs(self.config.daily_pnl) >= self.config.max_daily_loss:
            return False, f"Daily loss limit: {self.config.daily_pnl*100:.1f}%"
        
        # Consecutive losses
        if self.config.consecutive_losses >= self.config.consecutive_loss_limit:
            return False, f"Consecutive losses: {self.config.consecutive_losses}"
        
        # Portfolio heat
        active_risk = len(self.active_trades) * self.config.base_risk_pct
        if active_risk >= self.config.max_portfolio_heat:
            return False, f"Portfolio heat: {active_risk*100:.1f}%"
        
        # Maximum drawdown check
        if self.daily_stats['max_drawdown'] > 0.05:  # 5% max drawdown
            return False, f"Max drawdown exceeded: {self.daily_stats['max_drawdown']*100:.1f}%"
        
        return True, "Risk OK"
    
    def mobile_trending_analysis(self, ticker_data: Dict) -> List[Tuple[str, float, float]]:
        """Mobile-optimized trending analysis"""
        idr_pairs = {k: v for k, v in ticker_data.items() if k.endswith('_idr')}
        candidates = []
        
        for pair, data in idr_pairs.items():
            try:
                last_price = float(data['last'])
                open_price = float(data.get('open', data['low']))
                price_change = ((last_price - open_price) / open_price) * 100 if open_price > 0 else 0
                volume_idr = float(data.get('vol_idr', 0))
                
                # Basic filters
                if (price_change >= self.config.min_price_increase * 100 and 
                    price_change <= self.config.max_price_increase * 100 and 
                    volume_idr >= self.config.min_volume_idr):
                    
                    # Get technical indicators
                    indicators = self.calculate_mobile_indicators(pair)
                    
                    # Advanced analysis
                    is_safe, reason, confidence = self.advanced_market_analysis(pair, data, indicators)
                    
                    if is_safe and confidence > 0.7:
                        candidates.append((pair, price_change, confidence))
                        
            except (ValueError, KeyError):
                continue
        
        # Sort by confidence first, then price change
        candidates.sort(key=lambda x: (x[2], x[1]), reverse=True)
        
        # Mobile-friendly display
        if candidates:
            self.config.print_notification("🎯 Mobile Candidates:", "ANALYSIS")
            for i, (pair, change, confidence) in enumerate(candidates[:3]):  # Show top 3
                self.config.print_notification(
                    f"{i+1}. {pair}: {change:.1f}% (Score:{confidence:.2f})", 
                    "ANALYSIS"
                )
        
        return candidates
    
    def create_mobile_signature(self, body: str) -> str:
        """Mobile-optimized signature creation"""
        try:
            signature = hmac.new(
                self.secret_key.encode('utf-8'),
                body.encode('utf-8'),
                hashlib.sha512
            ).hexdigest()
            return signature
        except Exception as e:
            logging.error(f"Mobile signature creation failed: {str(e)}")
            raise
    
    def mobile_retry_request(self, func, *args, **kwargs):
        """Mobile-optimized retry with connection management"""
        max_retries = 2 if self.config.is_mobile else 3
        base_delay = 2 if self.config.is_mobile else 1
        
        for attempt in range(max_retries):
            try:
                return func(*args, **kwargs)
            except requests.exceptions.Timeout:
                if attempt < max_retries - 1:
                    delay = base_delay * (2 ** attempt)
                    self.config.print_notification(f"📱 Timeout, retry {attempt+1}/{max_retries} in {delay}s", "WARNING")
                    time.sleep(delay)
                    self.connection_retry_count += 1
            except requests.exceptions.ConnectionError:
                if attempt < max_retries - 1:
                    delay = base_delay * (2 ** attempt)
                    self.config.print_notification(f"📱 Connection error, retry {attempt+1}/{max_retries}", "WARNING")
                    time.sleep(delay)
                    self.connection_retry_count += 1
            except Exception as e:
                if attempt < max_retries - 1:
                    self.config.print_notification(f"📱 Request failed: {str(e)[:50]}", "WARNING")
                    time.sleep(base_delay)
                else:
                    logging.error(f"All mobile retries failed: {str(e)}")
                    return None
        return None
    
    def get_mobile_balance(self) -> Optional[Dict]:
        """Get account balance with mobile optimization"""
        def _get_balance():
            nonce = self.get_next_nonce()
            body = f"method=getInfo&nonce={nonce}"
            signature = self.create_mobile_signature(body)
            headers = {
                'Key': self.api_key,
                'Sign': signature,
                'Content-Type': 'application/x-www-form-urlencoded'
            }
            response = requests.post(
                f"{self.base_url}/tapi", 
                data=body, 
                headers=headers, 
                timeout=self.config.connection_timeout
            )
            response.raise_for_status()
            data = response.json()
            if data.get('success') == 1:
                return data['return']
            raise Exception(data.get('error', 'Unknown error'))
            
        balance = self.mobile_retry_request(_get_balance)
        if balance:
            self.current_balance = balance['balance']
        return balance
    
    def get_mobile_ticker(self) -> Optional[Dict]:
        """Get ticker data with mobile optimization"""
        def _get_ticker():
            response = requests.get(
                f"{self.base_url}/api/ticker_all", 
                timeout=self.config.connection_timeout
            )
            response.raise_for_status()
            data = response.json()
            if 'tickers' in data:
                return data['tickers']
            raise Exception("Invalid ticker response")
            
        return self.mobile_retry_request(_get_ticker)
    
    def get_next_nonce(self) -> int:
        """Generate unique nonce for mobile"""
        current_time = int(time.time() * 1000)
        if current_time <= self.last_nonce:
            self.last_nonce += 1
        else:
            self.last_nonce = current_time
        return self.last_nonce
    
    def place_mobile_buy_order(self, pair: str, price: float, confidence_score: float) -> Optional[str]:
        """Place buy order with mobile optimizations"""
        try:
            indicators = self.calculate_mobile_indicators(pair)
            dynamic_amount = self.smart_position_sizing(pair, price, indicators)
            quantity = dynamic_amount / price
            quantity = round(quantity, 8)
            
            def _place_buy():
                nonce = self.get_next_nonce()
                body = f"method=trade&pair={pair}&type=buy&price={price}&idr={dynamic_amount}&nonce={nonce}"
                signature = self.create_mobile_signature(body)
                headers = {
                    'Key': self.api_key,
                    'Sign': signature,
                    'Content-Type': 'application/x-www-form-urlencoded'
                }
                response = requests.post(
                    f"{self.base_url}/tapi", 
                    data=body, 
                    headers=headers, 
                    timeout=self.config.connection_timeout
                )
                response.raise_for_status()
                data = response.json()
                if data.get('success') == 1:
                    return data['return']['order_id']
                raise Exception(data.get('error', 'Unknown error'))
            
            order_id = self.mobile_retry_request(_place_buy)
            if order_id:
                # Enhanced stop loss calculation
                base_stop = price * (1 - self.config.stop_loss)
                
                # ATR-based stop loss
                if indicators.atr > 0:
                    atr_stop = price - (indicators.atr * self.config.atr_multiplier)
                    stop_loss_price = max(base_stop, atr_stop)  # Use wider stop
                else:
                    stop_loss_price = base_stop
                
                # Dynamic take profit based on volatility
                base_take_profit = price * (1 + self.config.take_profit)
                if indicators.volatility_score > 0.5:
                    # Higher volatility = higher take profit target
                    volatility_multiplier = 1 + (indicators.volatility_score * 0.5)
                    take_profit_price = price * (1 + (self.config.take_profit * volatility_multiplier))
                else:
                    take_profit_price = base_take_profit
                
                # Trailing stop calculation
                trailing_stop_price = price * (1 - self.config.trailing_stop)
                
                # Record enhanced trade
                self.config.coin_last_bought[pair] = time.time()
                self.active_trades[order_id] = {
                    'pair': pair,
                    'buy_price': price,
                    'quantity': quantity,
                    'take_profit_price': take_profit_price,
                    'stop_loss_price': stop_loss_price,
                    'trailing_stop_price': trailing_stop_price,
                    'highest_price': price,
                    'confidence_score': confidence_score,
                    'dynamic_amount': dynamic_amount,
                    'timestamp': datetime.now(),
                    'entry_indicators': indicators.to_dict(),
                    'is_mobile': self.config.is_mobile
                }
                
                self.trade_history.append({
                    'order_id': order_id,
                    'type': 'buy',
                    'pair': pair,
                    'price': price,
                    'quantity': quantity,
                    'amount': dynamic_amount,
                    'confidence': confidence_score,
                    'timestamp': str(datetime.now()),
                    'platform': 'mobile' if self.config.is_mobile else 'desktop'
                })
                
                self.daily_stats['trades_today'] += 1
                self.config.total_trades += 1
                
                # Mobile-friendly notification
                device_icon = "📱" if self.config.is_mobile else "💻"
                self.config.print_notification(
                    f"🟢 BUY {device_icon} {pair} | Rp{price:,.0f} | "
                    f"Qty:{quantity:.6f} | Amt:Rp{dynamic_amount:,.0f} | "
                    f"Score:{confidence_score:.2f}",
                    "BUY"
                )
                
                self.save_mobile_state()
                return order_id
            
        except Exception as e:
            self.config.print_notification(f"❌ Mobile buy failed {pair}: {str(e)[:50]}", "ERROR")
            return None
        
        return None
    
    def place_mobile_sell_order(self, pair: str, price: float, quantity: float, reason: str) -> bool:
        """Place sell order with mobile optimization"""
        try:
            def _place_sell():
                rounded_quantity = round(quantity, 8)
                nonce = self.get_next_nonce()
                coin = pair.split('_')[0]
                body = f"method=trade&pair={pair}&type=sell&price={price}&{coin}={rounded_quantity}&nonce={nonce}"
                signature = self.create_mobile_signature(body)
                headers = {
                    'Key': self.api_key,
                    'Sign': signature,
                    'Content-Type': 'application/x-www-form-urlencoded'
                }
                response = requests.post(
                    f"{self.base_url}/tapi", 
                    data=body, 
                    headers=headers, 
                    timeout=self.config.connection_timeout
                )
                response.raise_for_status()
                data = response.json()
                if data.get('success') == 1:
                    return True
                raise Exception(data.get('error', 'Unknown error'))
            
            success = self.mobile_retry_request(_place_sell)
            if success:
                self.trade_history.append({
                    'type': 'sell',
                    'pair': pair,
                    'price': price,
                    'quantity': quantity,
                    'reason': reason,
                    'timestamp': str(datetime.now()),
                    'platform': 'mobile' if self.config.is_mobile else 'desktop'
                })
                self.save_mobile_state()
                return True
                
        except Exception as e:
            self.config.print_notification(f"❌ Mobile sell failed {pair}: {str(e)[:50]}", "ERROR")
        
        return False
    
    def enhanced_mobile_monitoring(self, ticker_data: Dict):
        """Enhanced trade monitoring optimized for mobile"""
        if not self.active_trades:
            return
        
        completed_trades = []
        
        for order_id, trade_info in self.active_trades.items():
            try:
                pair = trade_info['pair']
                if pair not in ticker_data:
                    continue
                
                current_price = float(ticker_data[pair]['last'])
                buy_price = trade_info['buy_price']
                quantity = trade_info['quantity']
                confidence_score = trade_info.get('confidence_score', 0.5)
                
                # Update highest price for trailing stop
                if current_price > trade_info.get('highest_price', buy_price):
                    trade_info['highest_price'] = current_price
                    # Update trailing stop
                    new_trailing_stop = current_price * (1 - self.config.trailing_stop)
                    if new_trailing_stop > trade_info.get('trailing_stop_price', 0):
                        trade_info['trailing_stop_price'] = new_trailing_stop
                
                # Calculate P&L
                current_pnl_pct = ((current_price - buy_price) / buy_price) * 100
                current_pnl_amount = (current_price - buy_price) * quantity
                
                # Get current indicators
                current_indicators = self.calculate_mobile_indicators(pair)
                
                # Enhanced exit logic
                exit_triggered = False
                exit_reason = ""
                exit_price = current_price
                
                # 1. Take Profit
                if current_price >= trade_info['take_profit_price']:
                    exit_triggered = True
                    exit_reason = "TAKE_PROFIT"
                
                # 2. Trailing Stop Loss
                elif (self.config.use_trailing_stop and 
                      current_price <= trade_info.get('trailing_stop_price', 0)):
                    exit_triggered = True
                    exit_reason = "TRAILING_STOP"
                
                # 3. Regular Stop Loss
                elif current_price <= trade_info['stop_loss_price']:
                    exit_triggered = True
                    exit_reason = "STOP_LOSS"
                
                # 4. RSI Extreme Overbought Exit
                elif (current_indicators.rsi >= self.config.rsi_extreme_overbought and 
                      current_pnl_pct > 1.8):
                    exit_triggered = True
                    exit_reason = "RSI_EXTREME_OB"
                
                # 5. MACD Bearish Divergence
                elif (current_indicators.macd_line < current_indicators.signal_line and 
                      current_indicators.histogram < -0.001 and 
                      current_pnl_pct > 1.2):
                    exit_triggered = True
                    exit_reason = "MACD_BEARISH"
                
                # 6. Trend Weakness Exit
                elif (current_indicators.trend_strength < 0.3 and 
                      current_pnl_pct > 0.8):
                    exit_triggered = True
                    exit_reason = "TREND_WEAK"
                
                # 7. Time-based Exit (Mobile battery consideration)
                if self.config.time_based_exit:
                    holding_time = time.time() - trade_info['timestamp'].timestamp()
                    max_hold = self.config.max_holding_time
                    
                    if self.config.is_mobile:
                        max_hold *= 0.8  # Shorter holding time for mobile
                    
                    if holding_time > max_hold:
                        if current_pnl_pct > -0.5:  # Exit if not losing much
                            exit_triggered = True
                            exit_reason = "TIME_EXIT"
                        elif current_pnl_pct < -2.0:  # Force exit on big loss
                            exit_triggered = True
                            exit_reason = "TIME_FORCE"
                
                # 8. Volatility Spike Exit
                if current_indicators.volatility_score > 0.85 and current_pnl_pct > 0.5:
                    exit_triggered = True
                    exit_reason = "VOLATILITY_SPIKE"
                
                # Execute exit
                if exit_triggered:
                    if self.place_mobile_sell_order(pair, exit_price, quantity, exit_reason):
                        # Update statistics
                        if current_pnl_amount > 0:
                            self.daily_stats['profit_today'] += current_pnl_amount
                            self.config.consecutive_losses = 0
                            self.config.winning_trades += 1
                        else:
                            self.daily_stats['loss_today'] += abs(current_pnl_amount)
                            self.config.consecutive_losses += 1
                            
                            # Update max drawdown
                            drawdown = abs(current_pnl_amount) / trade_info['dynamic_amount']
                            if drawdown > self.daily_stats['max_drawdown']:
                                self.daily_stats['max_drawdown'] = drawdown
                        
                        # Mobile-friendly notification
                        pnl_type = "PROFIT" if current_pnl_amount > 0 else "LOSS"
                        device_icon = "📱" if self.config.is_mobile else "💻"
                        
                        self.config.print_notification(
                            f"🔴 {exit_reason} {device_icon} {pair} | "
                            f"P&L:{current_pnl_pct:.1f}% | Rp{current_pnl_amount:,.0f} | "
                            f"Hold:{(time.time() - trade_info['timestamp'].timestamp())/60:.0f}m",
                            pnl_type
                        )
                        
                        completed_trades.append(order_id)
                        
                else:
                    # Mobile-optimized monitoring display
                    if len(self.active_trades) <= 2:  # Show details only for few trades
                        pnl_symbol = "🟢" if current_pnl_pct > 0 else "🔴"
                        trailing_info = f"Trail:Rp{trade_info.get('trailing_stop_price', 0):,.0f}"
                        
                        self.config.print_notification(
                            f"{pnl_symbol} MONITOR {pair} | P&L:{current_pnl_pct:.1f}% | "
                            f"RSI:{current_indicators.rsi:.0f} | {trailing_info}",
                            "INFO"
                        )
                
            except Exception as e:
                self.config.print_notification(f"❌ Monitor error {order_id}: {str(e)[:30]}", "ERROR")
        
        # Remove completed trades
        for order_id in completed_trades:
            if order_id in self.active_trades:
                del self.active_trades[order_id]
        
        if completed_trades:
            self.save_mobile_state()
    
    def display_mobile_status(self):
        """Display mobile-optimized bot status"""
        try:
            balance = self.get_mobile_balance()
            if balance:
                idr_balance = float(balance['balance'].get('idr', 0))
                
                # Portfolio calculation
                active_value = sum(
                    trade['quantity'] * trade['buy_price'] 
                    for trade in self.active_trades.values()
                )
                total_portfolio = idr_balance + active_value
                
                # Mobile-friendly display
                device_icon = "📱" if self.config.is_mobile else "💻"
                
                self.config.print_notification(
                    f"{device_icon} Portfolio:Rp{total_portfolio:,.0f} | "
                    f"Free:Rp{idr_balance:,.0f} | Active:{len(self.active_trades)}", 
                    "INFO"
                )
                
                # Performance summary
                if self.config.total_trades > 0:
                    win_rate = (self.config.winning_trades / self.config.total_trades) * 100
                    daily_net = self.daily_stats['profit_today'] - self.daily_stats['loss_today']
                    
                    self.config.print_notification(
                        f"📊 Today:{self.daily_stats['trades_today']} | "
                        f"P&L:Rp{daily_net:,.0f} | WinRate:{win_rate:.0f}% | "
                        f"ConsLoss:{self.config.consecutive_losses}",
                        "INFO"
                    )
                    
                # Connection quality
                if self.connection_retry_count > 5:
                    self.config.print_notification(
                        f"⚠️ Connection issues: {self.connection_retry_count} retries", 
                        "WARNING"
                    )
                        
        except Exception as e:
            self.config.print_notification(f"❌ Status error: {str(e)[:30]}", "ERROR")
    
    def save_mobile_state(self):
        """Save bot state optimized for mobile storage"""
        try:
            # Only save if enough time has passed (reduce I/O)
            current_time = time.time()
            if current_time - self.last_save_time < 30:  # Save max every 30 seconds
                return
            
            # Prepare lightweight data for mobile
            volume_history_data = {}
            price_history_data = {}
            
            # Limit history size for mobile storage
            max_pairs = 15 if self.config.is_mobile else 25
            
            for i, (pair, volume_deque) in enumerate(self.volume_history.items()):
                if i >= max_pairs:
                    break
                volume_history_data[pair] = list(volume_deque)[-15:]  # Keep last 15 only
            
            for i, (pair, data) in enumerate(self.price_history.items()):
                if i >= max_pairs:
                    break
                price_history_data[pair] = {
                    'prices': list(data['prices'])[-25:],  # Reduced for mobile
                    'highs': list(data['highs'])[-15:],
                    'lows': list(data['lows'])[-15:],
                    'volumes': list(data['volumes'])[-15:]
                }
            
            state = {
                'active_trades': self.active_trades,
                'trade_history': self.trade_history[-50:],  # Keep last 50 trades only
                'current_balance': self.current_balance,
                'last_nonce': self.last_nonce,
                'coin_last_bought': self.config.coin_last_bought,
                'volume_history': volume_history_data,
                'price_history': price_history_data,
                'daily_stats': self.daily_stats,
                'daily_pnl': self.config.daily_pnl,
                'consecutive_losses': self.config.consecutive_losses,
                'total_trades': self.config.total_trades,
                'winning_trades': self.config.winning_trades,
                'connection_retry_count': self.connection_retry_count,
                'is_mobile': self.config.is_mobile,
                'last_save': str(datetime.now())
            }
            
            # Use mobile-specific filename
            filename = 'mobile_state.json' if self.config.is_mobile else 'desktop_state.json'
            
            with open(filename, 'w') as f:
                json.dump(state, f, default=str, indent=1)  # Compact indent for mobile
            
            self.last_save_time = current_time
                
        except Exception as e:
            logging.error(f"Failed to save mobile state: {str(e)}")
    
    def load_mobile_state(self):
        """Load bot state with mobile compatibility"""
        state_files = [
            'mobile_state.json' if self.config.is_mobile else 'desktop_state.json',
            'enhanced_state.json',
            'bot_state.json'
        ]
        
        for state_file in state_files:
            if os.path.exists(state_file):
                try:
                    with open(state_file, 'r') as f:
                        state = json.load(f)
                    
                    # Load core data
                    self.active_trades = state.get('active_trades', {})
                    self.trade_history = state.get('trade_history', [])
                    self.current_balance = state.get('current_balance', {'idr': 0})
                    self.last_nonce = state.get('last_nonce', 0)
                    self.config.coin_last_bought = state.get('coin_last_bought', {})
                    
                    # Load statistics
                    self.daily_stats = state.get('daily_stats', {
                        'trades_today': 0,
                        'profit_today': 0.0,
                        'loss_today': 0.0,
                        'win_rate': 0.0,
                        'max_drawdown': 0.0,
                        'last_reset': datetime.now().date()
                    })
                    
                    self.config.daily_pnl = state.get('daily_pnl', 0.0)
                    self.config.consecutive_losses = state.get('consecutive_losses', 0)
                    self.config.total_trades = state.get('total_trades', 0)
                    self.config.winning_trades = state.get('winning_trades', 0)
                    self.connection_retry_count = state.get('connection_retry_count', 0)
                    
                    # Load history data
                    volume_data = state.get('volume_history', {})
                    self.volume_history = {}
                    for pair, volume_list in volume_data.items():
                        self.volume_history[pair] = deque(volume_list, maxlen=self.config.volume_history_length)
                    
                    price_data = state.get('price_history', {})
                    self.price_history = {}
                    for pair, data in price_data.items():
                        self.price_history[pair] = {
                            'prices': deque(data.get('prices', []), maxlen=50),
                            'highs': deque(data.get('highs', []), maxlen=25),
                            'lows': deque(data.get('lows', []), maxlen=25),
                            'volumes': deque(data.get('volumes', []), maxlen=25)
                        }
                    
                    platform = "mobile" if self.config.is_mobile else "desktop"
                    self.config.print_notification(f"✅ {platform} state loaded from {state_file}", "SUCCESS")
                    return
                    
                except Exception as e:
                    continue
        
        self.config.print_notification("📝 Starting with fresh mobile state", "INFO")
    
    def get_account_balance(self):
        """Wrapper for mobile balance"""
        return self.get_mobile_balance()
    
    def run_mobile_enhanced_bot(self):
        """Main mobile-enhanced bot execution loop"""
        platform = "MOBILE (Termux)" if self.config.is_mobile else "DESKTOP"
        self.config.print_notification(f"🚀 {platform} CRYPTO BOT STARTED", "SUCCESS")
        self.config.display_mobile_config()
        
        # Test connection
        if not self.test_mobile_connection():
            self.config.print_notification("❌ Mobile connection failed!", "ERROR")
            return
        
        loop_count = 0
        last_status_display = 0
        
        try:
            while not self.signal_handler.shutdown_requested:
                loop_count += 1
                cycle_start = time.time()
                
                try:
                    # Status display (less frequent on mobile)
                    if time.time() - last_status_display > 120:  # Every 2 minutes
                        self.display_mobile_status()
                        last_status_display = time.time()
                    
                    # Enhanced risk check
                    risk_ok, risk_reason = self.enhanced_risk_management()
                    if not risk_ok:
                        self.config.print_notification(f"🛑 Trading halted: {risk_reason}", "RISK")
                        time.sleep(300)  # Wait 5 minutes
                        continue
                    
                    # Get market data
                    ticker_data = self.get_mobile_ticker()
                    if not ticker_data:
                        self.config.print_notification("❌ Failed to get mobile ticker", "ERROR")
                        time.sleep(self.config.error_delay)
                        continue
                    
                    # Update technical data
                    self.update_mobile_price_history(ticker_data)
                    
                    # Monitor existing trades
                    if self.active_trades:
                        if loop_count % 2 == 0:  # Every other loop for mobile
                            self.config.print_notification(f"👀 Monitoring {len(self.active_trades)} mobile trades...", "INFO")
                        self.enhanced_mobile_monitoring(ticker_data)
                    
                    # Look for new opportunities
                    if len(self.active_trades) < self.config.max_concurrent_trades:
                        # Skip during bad connection periods
                        if self.connection_retry_count > 10:
                            self.config.print_notification("⚠️ Too many connection issues, skipping new trades", "WARNING")
                            time.sleep(60)
                            self.connection_retry_count = max(0, self.connection_retry_count - 2)
                            continue
                        
                        # Check if it's optimal time for mobile trading
                        if self.is_optimal_mobile_time() or len(self.active_trades) == 0:
                            self.config.print_notification("🔍 Mobile scanning...", "INFO")
                            
                            candidates = self.mobile_trending_analysis(ticker_data)
                            
                            # Execute trades (limit for mobile)
                            trades_executed = 0
                            max_new_trades = 1 if self.config.is_mobile else 2
                            
                            for pair, price_change, confidence in candidates[:self.config.max_concurrent_trades]:
                                if len(self.active_trades) >= self.config.max_concurrent_trades:
                                    break
                                
                                if trades_executed >= max_new_trades:
                                    break
                                
                                if pair in ticker_data:
                                    current_price = float(ticker_data[pair]['last'])
                                    
                                    # Check if already trading
                                    already_trading = any(trade['pair'] == pair for trade in self.active_trades.values())
                                    if already_trading:
                                        continue
                                    
                                    # Final mobile validation
                                    indicators = self.calculate_mobile_indicators(pair)
                                    is_safe, reason, final_confidence = self.advanced_market_analysis(pair, ticker_data[pair], indicators)
                                    
                                    if is_safe and final_confidence >= 0.75:
                                        order_id = self.place_mobile_buy_order(pair, current_price, final_confidence)
                                        if order_id:
                                            trades_executed += 1
                                            time.sleep(5)  # Longer pause for mobile
                                    else:
                                        if loop_count % 4 == 0:  # Less frequent rejection messages
                                            self.config.print_notification(f"❌ {pair} rejected: {reason[:30]}", "WARNING")
                    
                    # Mobile-optimized performance info
                    cycle_time = time.time() - cycle_start
                    if loop_count % 10 == 0:  # Less frequent updates
                        optimal_icon = "✅" if self.is_optimal_mobile_time() else "⏰"
                        battery_friendly = "🔋" if cycle_time < 15 else "⚡"
                        
                        self.config.print_notification(
                            f"📈 Loop {loop_count} | {cycle_time:.1f}s {battery_friendly} | {optimal_icon}", 
                            "INFO"
                        )
                    
                    self.last_loop_time = time.time()
                    
                    # Mobile-optimized saves (less frequent)
                    if loop_count % 3 == 0:
                        self.save_mobile_state()
                    
                    # Adaptive sleep for mobile battery optimization
                    sleep_time = self.config.loop_delay
                    
                    if self.config.is_mobile:
                        # Battery optimization
                        if self.is_optimal_mobile_time():
                            sleep_time = max(15, sleep_time - 3)
                        else:
                            sleep_time = sleep_time + 5  # Longer sleep during off-peak
                        
                        if len(self.active_trades) == 0:
                            sleep_time = sleep_time + 10  # Even longer if no active trades
                    else:
                        # Desktop optimization
                        if self.is_optimal_mobile_time():
                            sleep_time = max(10, sleep_time - 5)
                        elif len(self.active_trades) > 0:
                            sleep_time = max(8, sleep_time - 3)
                    
                    time.sleep(sleep_time)
                    
                except KeyboardInterrupt:
                    self.config.print_notification("⏹️ Mobile bot shutdown requested...", "WARNING")
                    self.signal_handler.shutdown_requested = True
                    break
                except Exception as e:
                    error_msg = str(e)[:50] if self.config.is_mobile else str(e)
                    self.config.print_notification(f"❌ Mobile loop error: {error_msg}", "ERROR")
                    logging.error(f"Mobile loop error: {str(e)}")
                    time.sleep(self.config.error_delay)
                    
        except KeyboardInterrupt:
            self.config.print_notification("⏹️ Mobile bot stopped by user", "WARNING")
        except Exception as e:
            self.config.print_notification(f"💥 Mobile critical error: {str(e)[:50]}", "ERROR")
            logging.critical(f"Mobile critical error: {str(e)}")
        finally:
            self.config.print_notification("💾 Saving final mobile state...", "INFO")
            self.save_mobile_state()
            platform = "Mobile" if self.config.is_mobile else "Desktop"
            self.config.print_notification(f"🏁 {platform} bot shutdown complete", "SUCCESS")

# MOBILE-SAFE INPUT FUNCTIONS
def mobile_safe_input(prompt: str, default: str = "") -> str:
    """Mobile-safe input function for Termux compatibility"""
    try:
        # Add mobile-friendly prompt indicator
        mobile_prompt = f"📱 {prompt}" if detect_mobile() else f"💻 {prompt}"
        result = input(mobile_prompt).strip()
        return result if result else default
    except KeyboardInterrupt:
        print("\n⏹️ Input cancelled")
        return ""
    except EOFError:
        print("\n⏹️ Input stream closed")
        return ""
    except Exception as e:
        print(f"\n❌ Input error: {str(e)}")
        return ""

def detect_mobile() -> bool:
    """Detect if running on mobile (Termux)"""
    termux_indicators = [
        os.environ.get('PREFIX', '').startswith('/data/data/com.termux'),
        os.path.exists('/data/data/com.termux'),
        'termux' in os.environ.get('PATH', '').lower(),
        os.environ.get('ANDROID_DATA') is not None,
        os.environ.get('TERMUX_VERSION') is not None
    ]
    return any(termux_indicators)

def setup_mobile_config() -> MobileEnhancedConfig:
    """Setup mobile-optimized configuration"""
    is_mobile = detect_mobile()
    platform = "MOBILE (Termux)" if is_mobile else "DESKTOP"
    
    print(f"\n🔧 {platform} BOT CONFIGURATION")
    print("=" * 40)
    
    config = MobileEnhancedConfig()
    
    try:
        # Mobile-optimized configuration
        if is_mobile:
            print("📱 Mobile optimizations detected and applied!")
            print("   • Reduced memory usage")
            print("   • Battery-friendly intervals")
            print("   • Smaller position sizes")
            print("   • Conservative risk management")
        
        # Essential settings only for mobile
        print(f"\n💰 TRADING SETUP")
        current_amount = config.trade_amount
        new_amount = mobile_safe_input(f"Trade amount (current: Rp{current_amount:,}): ")
        if not new_amount:
            return config
        if new_amount.isdigit():
            config.trade_amount = int(new_amount)
        
        # Risk settings
        print(f"\n⚠️ RISK MANAGEMENT")
        current_tp = config.take_profit * 100
        new_tp = mobile_safe_input(f"Take profit % (current: {current_tp:.1f}%): ")
        if not new_tp:
            return config
        if new_tp:
            try:
                config.take_profit = float(new_tp) / 100
            except ValueError:
                pass
        
        current_sl = config.stop_loss * 100
        new_sl = mobile_safe_input(f"Stop loss % (current: {current_sl:.1f}%): ")
        if not new_sl:
            return config
        if new_sl:
            try:
                config.stop_loss = float(new_sl) / 100
            except ValueError:
                pass
        
        # Save configuration
        save_config = mobile_safe_input(f"\n💾 Save configuration? (y/N): ")
        if not save_config:
            return config
        if save_config.lower() == 'y':
            config.save_config()
            print("✅ Mobile configuration saved!")
        
    except KeyboardInterrupt:
        print("\n⏹️ Mobile configuration cancelled")
    
    return config

def display_mobile_banner():
    """Display mobile-optimized banner"""
    is_mobile = detect_mobile()
    platform = "📱 MOBILE (Termux)" if is_mobile else "💻 DESKTOP"
    
    print(f"\n🚀 ENHANCED CRYPTO BOT - {platform}")
    print("=" * 50)
    print("✨ Mobile-Enhanced Features:")
    print("   • Smart Position Sizing & Risk Management")
    print("   • Advanced Technical Analysis (RSI, MACD, BB)")
    print("   • Trailing Stop Loss & Dynamic Take Profit")
    print("   • Volume Spike Detection & Trend Following")
    print("   • Battery-Optimized for Mobile Trading")
    print("   • Enhanced Connection Retry Logic")
    print("   • Mobile-Friendly Display & Notifications")
    print("   • Automatic State Management & Recovery")
    
    if is_mobile:
        print("\n📱 MOBILE OPTIMIZATIONS:")
        print("   ✓ Reduced memory usage")
        print("   ✓ Battery-friendly intervals")
        print("   ✓ Connection retry handling")
        print("   ✓ Compact data storage")
        print("   ✓ Optimized for Termux environment")
    
    print("=" * 50)

def main():
    """Enhanced main function with mobile optimization"""
    try:
        display_mobile_banner()
        
        # Configuration
        setup = mobile_safe_input("\n🔧 Configure settings? (y/N): ")
        if not setup:
            return
            
        if setup.lower() == 'y':
            config = setup_mobile_config()
        else:
            config = MobileEnhancedConfig()
        
        # API credentials
        print(f"\n🔑 API CREDENTIALS")
        api_key = mobile_safe_input("Indodax API Key: ")
        if not api_key:
            return
            
        secret_key = mobile_safe_input("Indodax Secret Key: ")
        if not secret_key:
            return
        
        if not api_key or not secret_key:
            print("❌ Error: API credentials required!")
            return
        
        if len(api_key) < 10 or len(secret_key) < 10:
            print("⚠️ Warning: API credentials seem short. Verify?")
            confirm = mobile_safe_input("Continue anyway? (y/N): ")
            if not confirm or confirm.lower() != 'y':
                return
        
        # Enhanced risk acknowledgment
        platform = "mobile" if config.is_mobile else "desktop"
        print(f"\n⚠️ RISK DISCLAIMER - {platform.upper()} TRADING")
        print("Cryptocurrency trading involves HIGH RISK of loss.")
        print("This bot uses advanced algorithms but cannot guarantee profits.")
        print(f"Settings: Rp{config.trade_amount:,}/trade, {config.stop_loss*100:.1f}% SL, {config.take_profit*100:.1f}% TP")
        print("Only trade with money you can afford to lose completely.")
        
        acknowledge = mobile_safe_input("\nI understand all risks and want to proceed (type 'YES'): ")
        if not acknowledge:
            return
            
        if acknowledge.upper() != 'YES':
            print("❌ Risk not acknowledged. Exiting for your safety...")
            return
        
        try:
            # Initialize mobile-enhanced bot
            bot = MobileEnhancedCryptoBot(api_key, secret_key, config)
            
            # Final confirmation
            platform_icon = "📱" if config.is_mobile else "💻"
            print(f"\n🎯 READY TO START {platform_icon}")
            start = mobile_safe_input("Start trading bot? (y/N): ")
            if not start:
                return
                
            if start.lower() == 'y':
                print(f"\n🚀 Starting {platform} bot... Press Ctrl+C to stop safely")
                print("💡 Tip: Keep your device charged and connected to internet")
                bot.run_mobile_enhanced_bot()
            else:
                print("❌ Bot not started.")
                
        except ValueError as e:
            print(f"❌ Configuration Error: {str(e)}")
        except KeyboardInterrupt:
            print("\n⏹️ Bot startup cancelled")
        except Exception as e:
            print(f"❌ Startup error: {str(e)}")
            logging.critical(f"Main function error: {str(e)}")
            
    except KeyboardInterrupt:
        print("\n⏹️ Program cancelled")
    except Exception as e:
        print(f"❌ Fatal error: {str(e)}")
        logging.critical(f"Fatal error: {str(e)}")

if __name__ == "__main__":
    try:
        main()
    except KeyboardInterrupt:
        print("\n⏹️ Program terminated")
        sys.exit(0)
    except Exception as e:
        print(f"❌ System error: {str(e)}")
        logging.critical(f"System error: {str(e)}")
        sys.exit(1)