"""
Monitoring and analytics script for Mediguide AI
"""
import requests
import time
import json
from datetime import datetime
from collections import defaultdict

class MediguideMonitor:
    """Monitor Mediguide AI API performance and usage"""
    
    def __init__(self, api_url="http://localhost:8000", api_key="your_secure_api_key_here"):
        self.api_url = api_url
        self.api_key = api_key
        self.stats = defaultdict(int)
        self.response_times = []
    
    def check_health(self):
        """Check API health"""
        try:
            response = requests.get(f"{self.api_url}/health", timeout=5)
            return response.status_code == 200
        except Exception as e:
            print(f"Health check failed: {e}")
            return False
    
    def test_endpoint(self, message, language="en"):
        """Test chat endpoint and measure response time"""
        headers = {
            "Authorization": f"Bearer {self.api_key}",
            "Content-Type": "application/json"
        }
        data = {
            "message": message,
            "language": language
        }
        
        start_time = time.time()
        try:
            response = requests.post(
                f"{self.api_url}/chat",
                headers=headers,
                json=data,
                timeout=60
            )
            end_time = time.time()
            
            response_time = end_time - start_time
            self.response_times.append(response_time)
            
            if response.status_code == 200:
                self.stats['successful_requests'] += 1
                return {
                    'success': True,
                    'response_time': response_time,
                    'data': response.json()
                }
            else:
                self.stats['failed_requests'] += 1
                return {
                    'success': False,
                    'status_code': response.status_code,
                    'response_time': response_time
                }
        except Exception as e:
            self.stats['failed_requests'] += 1
            return {
                'success': False,
                'error': str(e)
            }
    
    def run_performance_test(self, num_requests=10):
        """Run performance test"""
        print("=" * 60)
        print("Mediguide AI - Performance Test")
        print("=" * 60)
        
        test_questions = [
            ("What are symptoms of fever?", "en"),
            ("बुखार के लक्षण क्या हैं", "hi"),
            ("How to prevent diabetes?", "en"),
            ("What causes headache?", "en"),
        ]
        
        print(f"\nRunning {num_requests} requests...")
        
        for i in range(num_requests):
            question, lang = test_questions[i % len(test_questions)]
            print(f"\nRequest {i+1}/{num_requests}: {question[:50]}...")
            
            result = self.test_endpoint(question, lang)
            
            if result['success']:
                print(f"✓ Success - Response time: {result['response_time']:.2f}s")
            else:
                print(f"✗ Failed - {result.get('error', result.get('status_code'))}")
        
        self.print_statistics()
    
    def print_statistics(self):
        """Print performance statistics"""
        print("\n" + "=" * 60)
        print("Performance Statistics")
        print("=" * 60)
        
        total_requests = self.stats['successful_requests'] + self.stats['failed_requests']
        success_rate = (self.stats['successful_requests'] / total_requests * 100) if total_requests > 0 else 0
        
        print(f"\nTotal Requests: {total_requests}")
        print(f"Successful: {self.stats['successful_requests']}")
        print(f"Failed: {self.stats['failed_requests']}")
        print(f"Success Rate: {success_rate:.1f}%")
        
        if self.response_times:
            avg_time = sum(self.response_times) / len(self.response_times)
            min_time = min(self.response_times)
            max_time = max(self.response_times)
            
            print(f"\nResponse Times:")
            print(f"  Average: {avg_time:.2f}s")
            print(f"  Min: {min_time:.2f}s")
            print(f"  Max: {max_time:.2f}s")
    
    def continuous_monitoring(self, interval=60):
        """Continuously monitor API health"""
        print("=" * 60)
        print("Mediguide AI - Continuous Monitoring")
        print("=" * 60)
        print(f"\nChecking health every {interval} seconds...")
        print("Press Ctrl+C to stop\n")
        
        try:
            while True:
                timestamp = datetime.now().strftime("%Y-%m-%d %H:%M:%S")
                is_healthy = self.check_health()
                
                status = "✓ HEALTHY" if is_healthy else "✗ UNHEALTHY"
                print(f"[{timestamp}] {status}")
                
                if not is_healthy:
                    print("  WARNING: API is not responding!")
                    # Here you could send alerts (email, Slack, etc.)
                
                time.sleep(interval)
        except KeyboardInterrupt:
            print("\n\nMonitoring stopped.")

if __name__ == "__main__":
    import sys
    
    monitor = MediguideMonitor()
    
    if len(sys.argv) > 1 and sys.argv[1] == "monitor":
        # Continuous monitoring mode
        monitor.continuous_monitoring(interval=30)
    else:
        # Performance test mode
        monitor.run_performance_test(num_requests=5)
