"""
Order Manager Module
Handles order data storage and operations
"""

import json
import uuid
from datetime import datetime
from pathlib import Path
from typing import List, Dict, Optional


class OrderManager:
    """Manages order data and operations"""
    
    def __init__(self, data_file: str = 'data/orders.json'):
        """
        Initialize OrderManager
        
        Args:
            data_file: Path to JSON file storing orders
        """
        self.data_file = Path(data_file)
        self.data_file.parent.mkdir(parents=True, exist_ok=True)
        self._ensure_data_file()
    
    def _ensure_data_file(self):
        """Ensure data file exists with default structure"""
        if not self.data_file.exists():
            self._save_data({'orders': []})
    
    def _load_data(self) -> Dict:
        """Load orders from JSON file"""
        try:
            with open(self.data_file, 'r') as f:
                return json.load(f)
        except (json.JSONDecodeError, FileNotFoundError):
            return {'orders': []}
    
    def _save_data(self, data: Dict):
        """Save orders to JSON file"""
        with open(self.data_file, 'w') as f:
            json.dump(data, f, indent=2)
    
    def get_total_orders(self) -> int:
        """
        Get total number of orders
        
        Returns:
            Total order count
        """
        data = self._load_data()
        return len(data.get('orders', []))
    
    def get_all_orders(self) -> List[Dict]:
        """
        Get all orders
        
        Returns:
            List of all orders
        """
        data = self._load_data()
        return data.get('orders', [])
    
    def get_order(self, order_id: str) -> Optional[Dict]:
        """
        Get specific order by ID
        
        Args:
            order_id: Order ID to retrieve
            
        Returns:
            Order dict or None if not found
        """
        data = self._load_data()
        for order in data.get('orders', []):
            if order.get('id') == order_id:
                return order
        return None
    
    def add_order(self, customer_name: str, amount: float, 
                  product: str = 'Unknown', status: str = 'pending') -> Dict:
        """
        Add a new order
        
        Args:
            customer_name: Customer name
            amount: Order amount
            product: Product name
            status: Order status
            
        Returns:
            Created order dict
        """
        data = self._load_data()
        
        new_order = {
            'id': str(uuid.uuid4()),
            'customer_name': customer_name,
            'product': product,
            'amount': amount,
            'status': status,
            'created_at': datetime.now().isoformat(),
            'updated_at': datetime.now().isoformat()
        }
        
        data['orders'].append(new_order)
        self._save_data(data)
        
        return new_order
    
    def update_order(self, order_id: str, **kwargs) -> Optional[Dict]:
        """
        Update an existing order
        
        Args:
            order_id: Order ID to update
            **kwargs: Fields to update
            
        Returns:
            Updated order dict or None if not found
        """
        data = self._load_data()
        
        for order in data.get('orders', []):
            if order.get('id') == order_id:
                order.update(kwargs)
                order['updated_at'] = datetime.now().isoformat()
                self._save_data(data)
                return order
        
        return None
    
    def delete_order(self, order_id: str) -> bool:
        """
        Delete an order
        
        Args:
            order_id: Order ID to delete
            
        Returns:
            True if deleted, False if not found
        """
        data = self._load_data()
        original_count = len(data.get('orders', []))
        
        data['orders'] = [
            o for o in data.get('orders', []) 
            if o.get('id') != order_id
        ]
        
        if len(data['orders']) < original_count:
            self._save_data(data)
            return True
        
        return False
    
    def get_stats(self) -> Dict:
        """
        Get order statistics
        
        Returns:
            Dictionary with order statistics
        """
        data = self._load_data()
        orders = data.get('orders', [])
        
        if not orders:
            return {
                'total_orders': 0,
                'total_revenue': 0.0,
                'average_order_value': 0.0,
                'orders_by_status': {},
                'recent_orders': []
            }
        
        total_orders = len(orders)
        total_revenue = sum(float(o.get('amount', 0)) for o in orders)
        average_order_value = total_revenue / total_orders if total_orders > 0 else 0
        
        # Count by status
        status_counts = {}
        for order in orders:
            status = order.get('status', 'unknown')
            status_counts[status] = status_counts.get(status, 0) + 1
        
        # Get recent orders (last 10)
        recent = sorted(
            orders,
            key=lambda x: x.get('created_at', ''),
            reverse=True
        )[:10]
        
        return {
            'total_orders': total_orders,
            'total_revenue': round(total_revenue, 2),
            'average_order_value': round(average_order_value, 2),
            'orders_by_status': status_counts,
            'recent_orders': recent
        }
